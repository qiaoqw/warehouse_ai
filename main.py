from dotenv import load_dotenv

load_dotenv()


def main():
    print("=" * 50)
    print("Welcome to Warehouse AI")
    print("=" * 50)
    print("\nAvailable Agents:")
    print("1. Metadata Agent - 元数据管理")
    print("2. Data Integration Agent - 数据集成")
    print("3. Layered Build Agent - 数仓分层建设")
    print("4. Task Manager Agent - 数仓任务管理")
    print("5. Metrics Build Agent - 指标建设")
    print("\n请选择 Agent (输入数字):")


if __name__ == "__main__":
    main()
