# 贡献指南 / Contributing

中文为主要维护语言。修改行为要求时，同步更新对应英文说明；保持证据等级、范围和限制等价。提交小而明确的改动，说明问题、行为变化与验证结果。

Chinese is the primary maintenance language. Update corresponding English guidance when changing behavior, preserving evidence strength, scope and constraints. Keep changes focused and explain the problem, behavior and validation.

```sh
python scripts/validate_skill.py .
python -m unittest discover -s tests -v
git diff --check
```

不提交真实论文、学生信息、文献全文、模板二进制、账号凭证或本机路径。测试使用合成材料；不要把 `PASS` 写给未执行的检查。提交内容须具备再分发权并接受仓库 MIT 许可。模板授权不明确时只提交规范，不提交原文件。

Do not submit real manuscripts, student information, full papers, binary templates, credentials or machine-specific paths. Test with synthetic data; never mark unperformed checks as passed. Contributions must be redistributable under the repository's MIT terms. If template rights are unclear, contribute guidance rather than the original file.
