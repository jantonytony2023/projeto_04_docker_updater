import schedule
import time

from updater.updater import check_for_updates
from config.config import CHECK_INTERVAL


def start_scheduler():

    print("Monitor iniciado")
    print(f"Verificação a cada {CHECK_INTERVAL} segundos")

    schedule.every(CHECK_INTERVAL).seconds.do(
        check_for_updates
    )

    while True:
        schedule.run_pending()
        time.sleep(1)
