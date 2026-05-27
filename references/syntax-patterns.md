# Syntax Patterns & Beginner Explanations

Common syntax patterns that confuse beginners, with reusable explanation templates. When annotating code blocks, match patterns here and adapt the explanation to the specific code.

## JavaScript / TypeScript

### Arrow Function

```js
const add = (a, b) => a + b;
```

**Beginner note:** The `=>` is an "arrow function" — a shorter way to write a function. `(a, b) => a + b` is equivalent to `function add(a, b) { return a + b; }`. If there's only one parameter, you can even skip the parentheses: `x => x * 2`. The `{}` and `return` are optional when the body is a single expression.

**Key signal:** `=>` in code.

### Async/Await

```js
const data = await fetch(url);
const json = await data.json();
```

**Beginner note:** `async/await` makes asynchronous code read top-to-bottom like normal code. `await` means "pause here and wait for this to finish before moving to the next line." Without it, you'd need `.then()` chains. The function containing `await` must be marked `async`.

**Key signal:** `async function` or `await` keyword.

### Destructuring Assignment

```js
const { name, age } = user;
const [first, second] = items;
```

**Beginner note:** Destructuring is a shortcut to "unpack" values. `const { name, age } = user` is the same as `const name = user.name; const age = user.age;` — but in one line. Curly braces `{}` destructure objects; square brackets `[]` destructure arrays by position.

**Key signal:** `const {` or `const [` with variable names inside.

### Template Literals

```js
const msg = `Hello, ${name}! You have ${count} messages.`;
```

**Beginner note:** Template literals use backticks (`` ` ``) instead of quotes and let you embed variables directly with `${}`. No more `'Hello, ' + name + '!'` concatenation.

**Key signal:** Backticks with `${}` inside.

### Spread Operator

```js
const merged = [...oldArray, newItem];
const copy = { ...original, overridden: 'new value' };
```

**Beginner note:** `...` (spread) "unpacks" an array or object. `[...old, item]` creates a new array with all of `old`'s items plus `item`. `{...obj, key: val}` creates a new object copying all of `obj`'s properties, then sets `key` to `val` (overriding if it already exists). It's commonly used to create updated copies without mutating the original.

**Key signal:** `...` before a variable name.

### Optional Chaining

```js
const city = user?.address?.city;
```

**Beginner note:** `?.` is "optional chaining" — it safely accesses nested properties without crashing if something in the middle is `null` or `undefined`. It's equivalent to: `user && user.address ? user.address.city : undefined`, but much shorter.

**Key signal:** `?.` in property access chains.

### Nullish Coalescing

```js
const name = input ?? 'default';
```

**Beginner note:** `??` returns the right-hand value only when the left-hand value is `null` or `undefined` (not `0`, `''`, or `false`). Use it for default values — it's safer than `||` because `||` treats `0` and `''` as falsy.

**Key signal:** `??` operator.

---

## Python

### List Comprehension

```python
squares = [x**2 for x in range(10) if x % 2 == 0]
```

**Beginner note:** List comprehensions build a new list in one line. This reads as: "give me `x**2` for each `x` in `range(10)`, but only when `x` is even." It replaces a 3-line for-loop with one readable line.

**Key signal:** `for` inside `[]`.

### Decorator

```python
@lru_cache(maxsize=128)
def expensive_function(n):
    ...
```

**Beginner note:** `@decorator_name` is a decorator — it wraps a function to add behavior without changing its code. Think of it as: `expensive_function = lru_cache(maxsize=128)(expensive_function)`. `@lru_cache` specifically memoizes the function (caches results so repeated calls with the same arguments return instantly).

**Key signal:** `@` above a `def` line.

### Context Manager / `with`

```python
with open('file.txt') as f:
    content = f.read()
```

**Beginner note:** `with` is a "context manager" — it automatically handles setup and cleanup. Here, it opens the file AND guarantees it will be closed, even if an error occurs inside the block. No need for `f.close()`.

**Key signal:** `with ... as ... :` pattern.

### f-string

```python
msg = f"Hello, {name}! You are {age} years old."
```

**Beginner note:** f-strings (formatted strings) let you embed variables and expressions directly inside a string with `{braces}`. The `f` before the quote is required. Much cleaner than `"Hello, " + name` or `"Hello, {}".format(name)`.

**Key signal:** `f"` or `f'` with `{}` inside.

### Type Hints

```python
def greet(name: str, count: int = 1) -> str:
    return f"Hello, {name}" * count
```

**Beginner note:** `name: str` is a type hint — it says "name should be a string." `-> str` says "this function returns a string." Type hints are optional and don't affect runtime, but they help IDEs catch mistakes and serve as live documentation.

**Key signal:** `: str`, `: int`, `-> ReturnType` in function signatures.

### Dictionary Comprehension

```python
word_len = {word: len(word) for word in ['hi', 'hello', 'hey']}
```

**Beginner note:** Same idea as list comprehension, but produces a dictionary. This reads as: "create a dict where each `word` maps to `len(word)`, for each word in the list." The `{key: value for item in iterable}` pattern builds dicts concisely.

**Key signal:** `{key: value for ... in ...}` pattern.

---

## Shell / Bash

### Pipe

```bash
cat file.txt | grep "error" | wc -l
```

**Beginner note:** `|` (pipe) takes the output of the command on the left and feeds it as input to the command on the right. A pipeline chains operations together — here: read the file → filter for lines containing "error" → count those lines. Data flows left to right.

**Key signal:** `|` between commands.

### Variable Expansion

```bash
echo "Path is: ${HOME}/projects"
result="${var:-default}"
```

**Beginner note:** `${VAR}` is variable expansion. `${VAR:-default}` means "use the value of VAR, or 'default' if VAR is unset or empty." The braces are required when the variable touches other text (`${HOME}/projects`) or when using modifiers like `:-`.

**Key signal:** `${}` in shell scripts.

---

## General Patterns (Multi-language)

### Method Chaining

```js
array.filter(x => x > 0).map(x => x * 2).sort()
```

**Beginner note:** Method chaining calls one method on the result of the previous one — like an assembly line. `filter()` picks items, the result goes to `map()` which transforms them, and the result goes to `sort()`. Each `.` moves the data one step further. This pattern is common because it's readable and avoids intermediate variables.

**Key signal:** `.method1().method2().method3()` pattern.

### Try/Catch (Error Handling)

**Beginner note:** `try/catch` is like a safety net. Code inside `try` runs normally. If something breaks (throws an error), execution jumps to `catch` instead of crashing the whole program. Use `finally` for cleanup code that must run whether or not there was an error.

### Import / Require Variations

- `import React from 'react'` — ES6 default import (JavaScript)
- `import { useState } from 'react'` — ES6 named import (JavaScript)
- `const fs = require('fs')` — CommonJS import (Node.js)
- `from flask import Flask` — Python import
- `import numpy as np` — Python import with alias

**Beginner note:** `import` or `require` pulls in code from another file or package so you can use it. Named imports (`{ useState }`) grab specific functions by name; default imports (`React`) grab the main export. Aliases (`as np`) create a short nickname for convenience.

### Class Definition & Constructor

**Beginner note:** `class` defines a blueprint for creating objects. The `constructor()` is a special method that runs automatically when you create a new instance (`new Dog("Rex")`). It sets up the initial state. Methods defined inside the class are shared across all instances.
