import subprocess
import datetime
import os

DB_NAME = os.getenv("DB_NAME", "ngxsu_testing_db_2210_18_demo")

COMMAND = [
    "python", "odoo-bin",
    "-c", "odoo.conf",
    "-d", DB_NAME,
    "--upgrade-path=OpenUpgrade-18.0/openupgrade_scripts/scripts",
    "--update", "all",
    "--stop-after-init",
    "--load=base,web,openupgrade_framework"
]

timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
log_dir = "logs"
os.makedirs(log_dir, exist_ok=True)
log_file = f"{log_dir}/migration_{timestamp}.log"

with open(log_file, "w") as log:
    process = subprocess.Popen(COMMAND, stdout=log, stderr=log)
    process.communicate()

if process.returncode != 0:
    print("Migration failed. See", log_file)
    exit(1)

print("Migration completed successfully. Log:", log_file)
