# Tauri 2 调试配置指南

## 配置概述

本项目已经配置了完整的Tauri 2调试环境，支持前端和后端的联合调试。

## 调试工具依赖

### VS Code 扩展

推荐安装以下扩展以获得最佳调试体验：

- [Tauri](https://marketplace.visualstudio.com/items?itemName=tauri-apps.tauri-vscode) - Tauri官方扩展
- [rust-analyzer](https://marketplace.visualstudio.com/items?itemName=rust-lang.rust-analyzer) - Rust语言支持
- [CodeLLDB](https://marketplace.visualstudio.com/items?itemName=vadimcn.vscode-lldb) - Rust调试器
- [Debugger for Chrome](https://marketplace.visualstudio.com/items?itemName=msjsdiag.debugger-for-chrome) - 前端调试
- [vscode-edge-devtools](https://marketplace.visualstudio.com/items?itemName=ms-edgedevtools.vscode-edge-devtools) - Edge DevTools

## 调试配置

### 1. Tauri: Dev

- **类型**: vscode-edge-devtools.debug
- **用途**: 启动Tauri开发模式并附加调试器
- **前置任务**: `npm: dev` (启动前端开发服务器)
- **环境变量**: 
  - `RUST_BACKTRACE=1` - 启用Rust回溯信息

### 2. Tauri: Build

- **类型**: vscode-edge-devtools.debug
- **用途**: 构建并调试Tauri应用
- **前置任务**: `npm: build` (构建前端代码)
- **环境变量**: 
  - `RUST_BACKTRACE=1` - 启用Rust回溯信息

### 3. Rust: Debug

- **类型**: lldb
- **用途**: 直接调试Rust后端代码
- **Cargo命令**: `cargo run --no-default-features`
- **环境变量**: 
  - `RUST_BACKTRACE=1` - 启用Rust回溯信息
  - `TAURI_DEV_PORT=1420` - 设置开发端口

### 4. Frontend: Debug

- **类型**: chrome
- **用途**: 调试前端Vue代码
- **调试URL**: `http://localhost:1420`
- **Source Maps**: 启用

### 5. Tauri: Full Debug (复合配置)

- **用途**: 同时调试前端和后端
- **包含配置**: 
  - `Frontend: Debug`
  - `Rust: Debug`

## 调试流程

### 基本调试步骤

1. **启动开发服务器**
   ```bash
   npm run dev
   ```

2. **启动Tauri应用**
   ```bash
   npm run tauri dev
   ```

3. **在VS Code中选择调试配置**
   - 按 `F5` 或点击调试面板
   - 选择合适的调试配置

### 前端调试

- 可以在Vue组件中设置断点
- 使用Chrome开发者工具调试DOM和网络请求
- 支持Source Maps，可直接调试TypeScript源码

### 后端调试

- 在Rust代码中设置断点
- 使用LLDB调试器查看变量和调用栈
- 启用`RUST_BACKTRACE=1`查看详细的错误信息

## 调试技巧

### 查看Rust日志

在开发模式下，Rust日志会输出到终端。可以通过设置环境变量调整日志级别：

```bash
RUST_LOG=debug npm run tauri dev
```

### 调试生产构建

```bash
npm run tauri build --debug
```

### 常见问题排查

1. **前端无法连接到后端**
   - 检查开发服务器是否运行在正确的端口(1420)
   - 检查防火墙设置
   - 查看终端日志中的错误信息

2. **Rust编译错误**
   - 运行 `cargo check` 检查代码
   - 查看详细的编译错误信息
   - 确保依赖版本兼容

3. **调试器无法附加**
   - 确保没有其他实例在运行
   - 尝试重新启动VS Code
   - 检查调试配置中的路径是否正确

## 构建和运行命令

### 前端命令

```bash
# 启动开发服务器
npm run dev

# 构建前端代码
npm run build

# 预览构建结果
npm run preview
```

### Tauri命令

```bash
# 启动Tauri开发模式
npm run tauri dev

# 构建Tauri应用(调试版本)
npm run tauri build --debug

# 构建Tauri应用(发布版本)
npm run tauri build
```

### Rust命令

```bash
# 检查Rust代码
cargo check

# 构建Rust代码
cargo build

# 运行Rust代码
cargo run

# 运行测试
cargo test
```

## 最佳实践

1. **使用复合调试配置** - 对于完整的应用调试，建议使用`Tauri: Full Debug`配置
2. **定期运行检查命令** - 经常运行`cargo check`和`npm run build`以确保代码质量
3. **启用Rust回溯** - 在开发环境中始终启用`RUST_BACKTRACE=1`
4. **使用日志记录** - 在关键代码位置添加日志，便于调试
5. **测试驱动开发** - 编写单元测试和集成测试，提高代码质量

## 调试快捷键

### VS Code 调试快捷键

- `F5` - 启动调试
- `Shift + F5` - 停止调试
- `F10` - 单步跳过
- `F11` - 单步调试
- `Shift + F11` - 单步跳出
- `Ctrl + Shift + F5` - 重新启动调试

## 注意事项

1. Tauri 2不再支持旧版的调试配置，需要使用新的调试方式
2. 确保VS Code和所有扩展都是最新版本
3. 在Windows上调试时，可能需要以管理员身份运行VS Code
4. 调试过程中，避免同时运行多个调试实例

## 参考文档

- [Tauri 2 官方文档](https://tauri.app/v2/docs/)
- [Rust 调试指南](https://doc.rust-lang.org/book/ch12-00-an-io-project.html)
- [VS Code 调试文档](https://code.visualstudio.com/docs/editor/debugging)

