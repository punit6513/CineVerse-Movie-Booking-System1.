import shutil
import datetime


def backup_database():

    date = datetime.datetime.now().strftime(
        "%d-%m-%Y"
    )


    shutil.copy(
        "movies.db",
        f"database/backup_{date}.db"
    )


backup_database()