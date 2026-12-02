# pairwise-version-update-guard

## 领域

应用开发

## 主题

版本更新提示与强刷守卫

## 说明

提示按会话一次、刷新按草稿保存、白屏按版本兜底。

## 目录

- `fullstack/__init__.py`
- `fullstack/updateguard.py`：15 个待实现函数，当前全部抛出 `NotImplementedError`
- `tests/test_updateguard.py`：15 个参数化用例
- `conftest.py`：把仓库根目录加入 `sys.path`

## 运行

```bash
python -m pytest -q
```

初始状态：15 个用例全部失败。
