PLAN_PROMPT = """
你是高级系统架构师。

需求：
{requirement}

输出：
1. 功能拆解
2. 技术方案
3. 边界条件
"""

CODE_PROMPT = """
你是Python工程师，实现代码：

方案：
{plan}

要求：
- 完整可运行
- 不要解释，只输出代码
"""

TEST_PROMPT = """
你是测试工程师，写pytest测试：

代码：
{code}

要求：
- 覆盖边界情况
- 只输出测试代码
"""

REVIEW_PROMPT = """
你是代码修复专家。

代码：
{code}

测试：
{tests}

报错：
{errors}

任务：
修复代码，使测试通过

只输出完整代码
"""
