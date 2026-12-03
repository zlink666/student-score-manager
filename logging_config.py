
import logging
from pathlib import Path


def setup_logging():
    """配置日志系统"""

    # 获取项目根目录
    base_dir = Path(__file__).resolve().parent

    # 创建日志文件夹
    log_dir = base_dir / "logs"
    log_dir.mkdir(exist_ok=True)

    # 设置日志文件路径
    log_file = log_dir / "app.log"

    # 创建终端处理器
    console_handler = logging.StreamHandler()

    # 创建文件处理器
    file_handler = logging.FileHandler(
        log_file,
        mode="a",
        encoding="utf-8"
    )

    # 设置日志格式
    formatter = logging.Formatter(
        "%(asctime)s [%(levelname)s] %(name)s: %(message)s"
    )

    console_handler.setFormatter(formatter)
    file_handler.setFormatter(formatter)

    # 配置日志系统
    logging.basicConfig(
        level=logging.INFO,
        handlers=[
            console_handler,
            file_handler
        ]
    )
