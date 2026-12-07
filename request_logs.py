import gitlab
import os
from dotenv import load_dotenv
from colorama import Fore, Style
import sys


load_dotenv()

# needed:
gl = gitlab.Gitlab(url="https://gitlab.cern.ch", private_token=os.getenv("GITLAB_API_KEY"))


project = gl.projects.get(os.getenv("PROJECT_ID"))
# project = gl.projects.get(248973)

# testing job: pass: 87814555
# fail: 87788471

def main():
    #dev
    # job = get_job(87788471)
    job = get_job(sys.argv[1])
    dict = retrieve_job_logs(job)
    show_job_logs_on_console(dict)

def get_job(id):
    job = project.jobs.get(id)
    return job


## create dictionary with id's and logfiles
def retrieve_job_logs(job):
    log_file = job.trace()
    dict = {'id': job.id, 'log_file': log_file.decode("utf-8"), 'status': job.status}
    return dict

def show_job_logs_on_console(dict):
    if dict["status"] == "failed":
        raise_exception_if_there_is_a_failed_job(dict)
    else:
        print(Fore.GREEN + f"SUCEEDED JOB: {dict["log_file"]} - STATUS: {dict["status"]}")
        print(Style.RESET_ALL + dict["log_file"])


def raise_exception_if_there_is_a_failed_job(job):
    print(Fore.RED + f"JOB ID: {job["id"]} - WITH STATUS: {job["status"]}")
    print(Style.RESET_ALL + job["log_file"])
    raise Exception("There are failed jobs present. See the log above. ")

# # saving in files on runner? or simply printing the outputs to terminal? -> which works and does not require a new job
# def save_job_logs(log_list):
#     if not os.path.exists("./logs"):
#         os.mkdir("logs")
#     else:
#         print("directory already exists!")
#     for log in log_list:
#         if not os.path.exists(f"./logs/Log_of_file {log["id"]}.txt"):
#             new_file = f"./logs/Log_of_file {log["id"]}.txt"
#             with open(new_file, "w", encoding='utf-8') as f:
#                 f.write(str(log["log_file"]))
#                 print(f"writing file with id: {log["id"]}")
#                 print(str(log["log_file"]))
#
#         else:
#             print("Log file already exists")


# def show_job_logs_on_console(log_list):
#     failed_job_list=[]
#     for log in log_list:
#         if log["status"] == "failed":
#             failed_job_list.append(log)
#             # print(f"failed job: {log["status"]} with id {log["id"]}")
#         else:
#             print(Fore.GREEN + f"SUCCEEDED JOB:  {log["id"]} STATUS: {log["status"]}")
#             print(Style.RESET_ALL + log["log_file"])
#
#     print(Fore.MAGENTA + "length of the failed job list: " + str(len(failed_job_list)))
#     if len(failed_job_list) != 0:
#         raise_exception_if_there_is_a_failed_job(failed_job_list)

# def raise_exception_if_there_is_a_failed_job(failed_job_list):
#     print("============================================================== LOGS OF FAILED JOBS: ===================================================================")
#     for job in failed_job_list:
#         print(Fore.RED + f"JOB ID: {job["id"]} - WITH STATUS: {job["status"]}")
#         print(Style.RESET_ALL + job["log_file"])
#     raise Exception("There are failed jobs present. See the logs above. ")





if __name__ == "__main__":
    main()