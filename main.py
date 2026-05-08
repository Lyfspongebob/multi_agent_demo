import sys
import autogen
from autogen import AssistantAgent, UserProxyAgent, GroupChat, GroupChatManager

# log_file = open("agent_log.txt", "w", encoding="utf-8")
# sys.stdout = log_file

config_list = [
    {
        "model": "deepseek-chat",
        "api_key": "",
        "base_url": "https://api.deepseek.com/v1"
    }
]

llm_config = {
    "config_list": config_list,
    "temperature": 0
}

# 程序员
programmer = AssistantAgent(
    name="Programmer",
    llm_config=llm_config,
    system_message="你负责开发Python代码。"
)

# 测试员
tester = AssistantAgent(
    name="Tester",
    llm_config=llm_config,
    system_message="你负责测试代码并寻找Bug。"
)

# 管理员
user_proxy = UserProxyAgent(
    name="Manager",
    human_input_mode="NEVER",
    code_execution_config={
        "work_dir": "workspace",
        "use_docker": False
    }
)

#群聊
groupchat = GroupChat(
    agents=[user_proxy, programmer, tester],
    messages=[],
    max_round=10,
    speaker_selection_method="round_robin"
)

# 群聊管理器
manager = GroupChatManager(
    groupchat=groupchat,
    llm_config=llm_config
)

# 启动群聊
user_proxy.initiate_chat(
    manager,
    message="""
开发一个学生成绩管理系统：

功能：
1. 添加学生成绩
2. 查询成绩
3. 删除成绩
4. 计算平均分

要求：
1. Programmer负责编写代码
2. Tester负责编写测试并检查Bug
3. 最终输出完整可运行项目
"""
)