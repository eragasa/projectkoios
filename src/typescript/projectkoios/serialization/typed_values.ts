import {
  type Node,
  type ParseError,
  parseTree,
  printParseErrorCode,
} from "jsonc-parser";

export type JsonScalar = null | boolean | number | string;

export interface JsonMapping {
  readonly [key: string]: JsonValue;
}

export type JsonValue = JsonScalar | readonly JsonValue[] | JsonMapping;

export interface DictionaryRecord {
  toDict(): SerializableMapping;
}

export interface SerializableMapping {
  readonly [key: string]: SerializableValue;
}

export type SerializableValue =
  | JsonScalar
  | DictionaryRecord
  | readonly SerializableValue[]
  | SerializableMapping;

const TYPE_TAG = "__projectkoios_type__";

export class TypedJsonValueCodec {
  public serializeBytes(value: SerializableValue): Uint8Array {
    const represented = this.serialize(value);
    return new TextEncoder().encode(
      `${JSON.stringify(represented, null, 2)}\n`,
    );
  }

  public deserializeBytes(wire: Uint8Array): SerializableValue {
    if (!(wire instanceof Uint8Array)) {
      throw new TypeError("wire must be Uint8Array");
    }
    let text: string;
    try {
      text = new TextDecoder("utf-8", { fatal: true }).decode(wire);
    } catch (error: unknown) {
      throw new Error("wire must be valid UTF-8", { cause: error });
    }
    const errors: ParseError[] = [];
    const root = parseTree(text, errors, {
      allowEmptyContent: false,
      allowTrailingComma: false,
      disallowComments: true,
    });
    if (errors.length > 0 || root === undefined) {
      const detail = errors
        .map((error) => `${printParseErrorCode(error.error)} at ${error.offset}`)
        .join("; ");
      throw new Error(
        `wire must be strict JSON${detail.length > 0 ? `: ${detail}` : ""}`,
      );
    }
    this.rejectDuplicateMembers(root);
    const represented: unknown = JSON.parse(text);
    return this.deserialize(this.jsonValue(represented));
  }

  public serialize(value: SerializableValue): JsonValue {
    if (
      value === null
      || typeof value === "boolean"
      || typeof value === "string"
    ) {
      return value;
    }
    if (typeof value === "number") {
      if (!Number.isFinite(value)) {
        throw new Error("floating values must be finite");
      }
      return value;
    }
    if (this.isDictionaryRecord(value)) {
      return this.serialize(value.toDict());
    }
    if (this.isSerializableArray(value)) {
      const items = value.map((item) => this.serialize(item));
      if (Object.isFrozen(value)) {
        return { [TYPE_TAG]: "tuple", items };
      }
      return items;
    }
    if (!this.isMapping(value)) {
      throw new TypeError("unsupported serializable value");
    }
    if (TYPE_TAG in value) {
      throw new Error(`mapping key ${TYPE_TAG} is reserved`);
    }
    const represented: Record<string, JsonValue> = {};
    for (const key of Object.keys(value).sort()) {
      const item = value[key];
      if (item === undefined) {
        throw new TypeError("mapping values must be serializable");
      }
      represented[key] = this.serialize(item);
    }
    return represented;
  }

  public deserialize(value: JsonValue): SerializableValue {
    if (
      value === null
      || typeof value === "boolean"
      || typeof value === "string"
    ) {
      return value;
    }
    if (typeof value === "number") {
      if (!Number.isFinite(value)) {
        throw new Error("floating values must be finite");
      }
      return value;
    }
    if (this.isJsonArray(value)) {
      return value.map((item) => this.deserialize(item));
    }
    if (!this.isJsonMapping(value)) {
      throw new TypeError("value must be a JSON mapping");
    }
    const tag = value[TYPE_TAG];
    if (tag === undefined) {
      const represented: Record<string, SerializableValue> = {};
      for (const [key, item] of Object.entries(value)) {
        represented[key] = this.deserialize(item);
      }
      return represented;
    }
    if (typeof tag !== "string") {
      throw new TypeError("typed JSON tags must be strings");
    }
    if (tag === "tuple") {
      if (
        Object.keys(value).length !== 2
        || !(TYPE_TAG in value)
        || !("items" in value)
      ) {
        throw new Error("typed JSON object fields do not match its tag");
      }
      const items = value.items;
      if (!this.isJsonArray(items)) {
        throw new TypeError("tuple items must be a JSON array");
      }
      return Object.freeze(items.map((item) => this.deserialize(item)));
    }
    throw new Error(`unknown typed JSON tag: ${tag}`);
  }

  private rejectDuplicateMembers(node: Node): void {
    if (node.type === "object") {
      const observed = new Set<string>();
      for (const property of node.children ?? []) {
        const keyNode = property.children?.[0];
        const valueNode = property.children?.[1];
        const key: unknown = keyNode?.value;
        if (typeof key !== "string" || valueNode === undefined) {
          throw new Error("wire contains a malformed JSON member");
        }
        if (observed.has(key)) {
          throw new Error(`duplicate JSON object key is forbidden: ${key}`);
        }
        observed.add(key);
        this.rejectDuplicateMembers(valueNode);
      }
      return;
    }
    if (node.type === "array") {
      for (const child of node.children ?? []) {
        this.rejectDuplicateMembers(child);
      }
    }
  }

  private jsonValue(value: unknown): JsonValue {
    if (
      value === null
      || typeof value === "boolean"
      || typeof value === "string"
    ) {
      return value;
    }
    if (typeof value === "number") {
      if (!Number.isFinite(value)) {
        throw new Error("floating values must be finite");
      }
      return value;
    }
    if (this.isUnknownArray(value)) {
      return value.map((item) => this.jsonValue(item));
    }
    if (!this.isUnknownMapping(value)) {
      throw new TypeError("value must belong to the JsonValue inventory");
    }
    const represented: Record<string, JsonValue> = {};
    for (const [key, item] of Object.entries(value)) {
      represented[key] = this.jsonValue(item);
    }
    return represented;
  }

  private isSerializableArray(
    value: SerializableValue,
  ): value is readonly SerializableValue[] {
    return Array.isArray(value);
  }

  private isJsonArray(value: JsonValue): value is readonly JsonValue[] {
    return Array.isArray(value);
  }

  private isUnknownArray(value: unknown): value is readonly unknown[] {
    return Array.isArray(value);
  }

  private isJsonMapping(value: JsonValue): value is JsonMapping {
    return typeof value === "object" && value !== null && !Array.isArray(value);
  }

  private isDictionaryRecord(value: object): value is DictionaryRecord {
    return "toDict" in value && typeof value.toDict === "function";
  }

  private isMapping(value: unknown): value is SerializableMapping {
    return this.isUnknownMapping(value);
  }

  private isUnknownMapping(
    value: unknown,
  ): value is Readonly<Record<string, unknown>> {
    if (typeof value !== "object" || value === null || Array.isArray(value)) {
      return false;
    }
    const prototype: object | null = Reflect.getPrototypeOf(value);
    return prototype === Object.prototype || prototype === null;
  }
}
