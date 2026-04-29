from stages.planner import generate_plan
from stages.coder import generate_code
from stages.tester import generate_tests
from stages.reviewer import fix_code
from executor import run_tests

MAX_ITER = 3

def run(requirement):
    print("📌 需求:", requirement)

    print("\n🧠 生成方案...")
    plan = generate_plan(requirement)
    print(plan)

    print("\n💻 生成代码...")
    code = generate_code(plan)

    for i in range(MAX_ITER):
        print(f"\n🧪 测试轮次 {i+1}")

        tests = generate_tests(code)
        out, err = run_tests(code, tests)

        print(out)

        if "failed" not in out.lower() and err == "":
            print("✅ 成功通过测试")
            return code

        print("🔧 自动修复中...")
        code = fix_code(code, tests, out + err)

    print("⚠️ 未完全通过，返回当前代码")
    return code


if __name__ == "__main__":
    requirement = "实现一个支持LRU淘汰策略的缓存类，包含get和put方法"
    final_code = run(requirement)

    print("\n======================")
    print("最终代码：\n")
    print(final_code)
