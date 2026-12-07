import gitlab
import os
from dotenv import load_dotenv
import sys
import json


load_dotenv()
gl = gitlab.Gitlab(url="https://gitlab.cern.ch", private_token=os.getenv("GITLAB_API_KEY"))

project = gl.projects.get(os.getenv("PROJECT_ID"))
# print(project)

pipeline = project.pipelines.get(sys.argv[1])
# pipeline = project.pipelines.get(16611433)

def main():
    list_pipeline_jobs = get_pipeline_jobs()
    transfer_job_data_to_json(list_pipeline_jobs)

def get_pipeline_jobs():
    jobs = pipeline.jobs.list(get_all=True)
    return jobs

def transfer_job_data_to_json(jobs):
    items = []
    for job in jobs:
        item = json.dumps({"id": job.id, "stage": job.stage, "name": job.name})
        items.append(item)

    with open("job_data.json", "w") as file:
        file.write("[")

        content_count = len(items)
        for item in items:
            if items.index(item) < content_count - 1:
                file.write(item + ",")
                print(item)
                print(json.loads(item))
            else:
                file.write(item)
        file.write("]")


if __name__ == "__main__":
    main()