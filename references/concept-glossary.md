# Concept Glossary

Common programming terms mapped to beginner-friendly definitions. When annotating documentation, pull definitions from here to keep explanations consistent across code blocks.

## General Architecture

| Term | EN Definition | 中文解释 |
|------|--------------|---------|
| API | A contract that lets two programs talk to each other — like a menu in a restaurant: you order from the menu, the kitchen makes it | 应用程序接口：两个程序之间通信的约定，像餐厅菜单一样 |
| middleware | A function that sits between the request and the response, inspecting or modifying data as it passes through | 中间件：在请求和响应之间运行的函数 |
| ORM | Object-Relational Mapping — a library that lets you talk to a database using objects/classes instead of writing raw SQL | 对象关系映射：用对象来操作数据库，不用手写 SQL |
| MVC | Model-View-Controller — a way to organize code by separating data (Model), UI (View), and logic (Controller) | 一种代码组织模式，把数据、界面和逻辑分开 |
| REST | A style of designing APIs using HTTP verbs (GET, POST, PUT, DELETE) to work with resources identified by URLs | 一种 API 设计风格，用 HTTP 动词操作 URL 资源 |
| CRUD | Create, Read, Update, Delete — the four basic operations you can do on any piece of data | 增删改查：对数据的四种基本操作 |
| endpoint | A specific URL path in an API that handles one kind of request | 接口地址：API 中处理特定请求的 URL |
| SDK | Software Development Kit — a pre-built toolbox of code someone else wrote so you don't have to start from scratch | 软件开发工具包：别人写好的代码工具箱 |
| CLI | Command Line Interface — a program you control by typing text commands instead of clicking buttons | 命令行界面：通过打字来控制的程序 |
| dependency | A third-party library or package your project needs to work | 依赖：项目运行需要的第三方库 |
| boilerplate | Repetitive code that's the same in every project — setup and configuration that frameworks try to minimize | 样板代码：每个项目都要重复写的配置和初始化代码 |

## Frontend / Web

| Term | EN Definition | 中文解释 |
|------|--------------|---------|
| DOM | Document Object Model — the browser's internal tree representation of your HTML, which JavaScript can read and change | 文档对象模型：浏览器内部对 HTML 的树状表示 |
| state | Data that changes over time in your app — the "memory" of what the user has done | 状态：应用中随时间变化的数据，记录用户做了什么 |
| props | Short for "properties" — data passed from a parent component down to a child component | 属性：从父组件传给子组件的数据 |
| hook | A special function in React that lets you "hook into" framework features like state and lifecycle from function components | Hook：React 中让函数组件使用框架特性的特殊函数 |
| useEffect | A React hook that runs side effects — fetching data, subscribing to events, updating the page title | React 钩子，用于执行副作用操作：获取数据、订阅事件等 |
| SPA | Single Page Application — a website that loads once and then updates in place instead of loading entirely new pages | 单页应用：加载一次后在原地更新的网站 |
| SSR | Server-Side Rendering — generating the HTML on the server instead of in the browser, so the page loads faster | 服务端渲染：在服务器生成 HTML，页面加载更快 |
| CORS | Cross-Origin Resource Sharing — a security rule browsers enforce that blocks websites from calling APIs on different domains unless allowed | 跨域资源共享：浏览器安全规则，限制跨域请求 |
| event loop | JavaScript's mechanism for handling async work — a loop that checks "is there anything to do?" and executes queued tasks one by one | 事件循环：JS 处理异步任务的机制 |

## Backend / Database

| Term | EN Definition | 中文解释 |
|------|--------------|---------|
| route | A mapping between a URL path and the function that handles it | 路由：URL 路径和处理函数的对应关系 |
| migration | A version-controlled script that changes your database schema — like Git but for database tables | 数据库迁移：版本控制的数据库结构变更脚本 |
| JWT | JSON Web Token — a signed piece of data (usually user info) that the server can verify hasn't been tampered with | JSON Web 令牌：服务器可以验证的签名数据，常用于身份认证 |
| connection pool | A cache of pre-opened database connections, so you don't waste time opening and closing them on every request | 连接池：预开启的数据库连接缓存，避免反复开关连接 |
| idempotent | An operation you can run multiple times and get the same result — like setting X=5 vs incrementing X by 1 | 幂等：执行多次结果相同的操作 |
| webhook | A URL the server calls automatically when something happens — a "call me back when this event occurs" | Webhook：事件发生时服务器自动调用的回调 URL |

## Programming Concepts

| Term | EN Definition | 中文解释 |
|------|--------------|---------|
| async/await | A cleaner way to write asynchronous code that looks like synchronous code — "await" means "pause here until this finishes" | async/await：一种让异步代码看起来像同步代码的写法 |
| Promise | An object representing a future value — like a receipt: you have proof the work was ordered, and the result will arrive later | Promise：代表未来值的对象，像一个"承诺" |
| closure | A function that "remembers" the variables from the scope where it was created, even after that scope is gone | 闭包：一个能记住自己出生时所在作用域变量的函数 |
| callback | A function you pass into another function to be called later, when the work is done or an event happens | 回调函数：传给另一个函数、稍后被调用的函数 |
| destructuring | A shorthand for pulling values out of objects or arrays into named variables | 解构：从对象或数组中快速取出值的简写语法 |
| spread operator | `...` — expands an array or object into its individual elements/properties | 展开运算符：`...` 把数组或对象展开成独立元素 |
| generic | A type placeholder that lets you write functions/classes that work with any type while still being type-safe | 泛型：让你编写能处理多种类型同时保持类型安全的占位符 |
| recursion | A function that calls itself to solve smaller and smaller versions of the same problem until it reaches a base case | 递归：函数调用自己来解决问题的编程技巧 |
| memoization | Caching a function's result so you don't recompute it when the same inputs occur again | 记忆化：缓存函数结果，避免重复计算 |
| pure function | A function that always returns the same output for the same input and has no side effects — it doesn't change anything outside itself | 纯函数：同样输入永远得同样输出，且不改变外部任何东西的函数 |
| side effect | Anything a function does besides returning a value — like writing to a file, changing a global variable, or making an API call | 副作用：函数除了返回值之外做的任何事情 |
| mutable / immutable | Mutable = can be changed after creation (like arrays in JS). Immutable = can't be changed; you create a new copy instead (like strings in JS) | 可变/不可变：创建后能否被修改 |
