from loguru import logger

logger.add(
    "greenlaw.log",
    format="{time} | {level} | {message}",
    level="INFO",
    rotation="5 MB"
)
