# Getting Structured Output from LangChain — Python vs TypeScript

---

## [INTRO — 0:00]

Hey, quick one today. If you've used LangChain's `with_structured_output`, you've probably run into this situation — you define a schema, but then you're not sure how to safely access the result. And the way Python handles this is actually significantly cleaner than TypeScript. Let's get into it.

---

## [SETUP — 0:20]

Here's the Python setup. We have a Groq LLM, a prompt template, and a Pydantic model called `ResearchReport` with three fields: `summary`, `key_points`, and `difficulty`.

```python
class ResearchReport(BaseModel):
    summary: str
    key_points: list[str]
    difficulty: str

structured_llm = llm.with_structured_output(ResearchReport)
chain = prompt | structured_llm
result = chain.invoke({"exp_level": "Senior", "topic": "Temporal workflow orchestration"})
```

---

## [THE PROBLEM — 0:40]

Now here's where people get tripped up. You try to access `result.summary` directly — but you get a type warning:

> *"BaseModel is not assignable to ResearchReport"*

That's because `chain.invoke()` is typed to return `dict | BaseModel` — too broad. The type checker doesn't know it's *your* specific subclass.

---

## [THE PYTHON SOLUTION — 1:00]

The clean fix is a guard with a raise:

```python
if not isinstance(result, ResearchReport):
    raise TypeError(f"Expected ResearchReport, got {type(result)}")

print(result.summary)
print(result.key_points)
```

Pylance automatically **narrows the type** after an `isinstance` check — no extra code needed. The warning disappears, you get full autocomplete, and you crash loudly if the output is wrong instead of getting a cryptic error later.

---

## [NOW IN TYPESCRIPT — 1:25]

Here's the same thing in TypeScript using Zod, which is the LangChain TS equivalent of Pydantic:

```typescript
const researchReport = z.object({
  summary: z.string(),
  key_points: z.array(z.string()),
  difficulty: z.string(),
});

const structuredLlm = llm.withStructuredOutput(researchReport);
const result = await chain.invoke({ exp_level: "Senior", topic: "Temporal workflow orchestration" });
```

Now to safely narrow the type, you can't just use `instanceof` — Zod schemas are not classes. You have to write a **custom type guard**:

```typescript
function isResearchReport(val: unknown): val is z.infer<typeof researchReport> {
  return researchReport.safeParse(val).success;
}

if (!isResearchReport(result)) {
  throw new Error(`Unexpected output type`);
}

console.log(result.summary);
```

That's boilerplate you have to write yourself, every time, for every schema.

---

## [THE COMPARISON — 2:05]

Here's why Python wins this one:

- **`isinstance`** is a built-in that both the runtime and the type checker understand natively. TypeScript has no equivalent for runtime objects — you need Zod's `.safeParse()` or a manual type guard function.
- **Pydantic models are real classes** — so `isinstance` just works. Zod schemas are validator objects, not classes, so TypeScript can't use `instanceof` on them.
- **Type narrowing is automatic** in Python after `isinstance`. In TypeScript you have to teach the compiler what the check means by writing a type predicate (`val is T`) yourself.
- **Validation and serialization** are first-class in Pydantic — `.model_dump()`, `.model_validate()`, JSON schema generation all built in. Zod does this too, but the ergonomics are more verbose.

---

## [OUTRO — 2:40]

TypeScript is great, but for LLM output validation Python's type system and Pydantic just fit the problem better. `isinstance`, type narrowing, and Pydantic together give you safety and clean code with almost no boilerplate. See you in the next one.
