
# 学生成绩管理系统

## 一、项目介绍

这是一个基于 Python 开发的命令行学生成绩管理系统。

主要用于练习 Python 基础语法、函数封装、模块化编程、文件操作和 JSON 数据持久化。

## 二、功能介绍

1. 添加学生信息
2. 查看所有学生
3. 根据学号或姓名查询学生
4. 修改学生姓名和成绩
5. 删除学生信息
6. 学生成绩统计
7. 学生成绩排名
8. JSON 数据保存与读取

## 三、技术栈

- Python
- JSON
- Git
- GitHub
- VSCode

## 四、项目结构

```text
student-score-manager/
│
├── main.py
├── student_manager.py
├── scores_statistics.py
├── storage.py
├── README.md
└── .gitignore
```

## 五、运行方法

确保电脑已经安装 Python。

在项目根目录打开终端，执行：

```bash
python main.py
```

## 六、数据存储

项目使用 JSON 文件保存学生数据。

程序首次运行时，如果不存在 students.json，
会自动创建空学生列表。

学生信息在添加、修改或删除后自动保存。

## 七、学习目标

通过本项目练习：

- Python 基础语法
- 列表和字典
- 函数与模块化编程
- 异常处理
- 文件读写
- JSON 数据持久化
- Git 版本控制
