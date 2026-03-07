import logging
import allure

class AllureLoggingHandler(logging.Handler):

    def emit(self, record):
        with allure.step(f"LOG: {record.levelname}"):
            allure.attach(
                self.format(record),
                name="log",
                attachment_type=allure.attachment_type.TEXT
            )

def setup_logger(name, level=logging.INFO):
    logger = logging.getLogger(name)
    logger.setLevel(level)
    
    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)
    
    allure_handler = AllureLoggingHandler()
    allure_handler.setFormatter(formatter)
    logger.addHandler(allure_handler)
    
    return logger