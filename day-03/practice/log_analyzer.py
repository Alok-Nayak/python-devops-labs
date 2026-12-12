import json

def read_logs():
    # #option1

    # file = (open("app.log", "r"))
    # print(file.readlines())
    # file.close()

    #option2

    with open("app.log", "r") as file:
        return file.readlines()

def analyze(lines):
    log_count={
        "INFO": 0,
        "WARNING": 0,
        "ERROR": 0
    }
    for line in lines:
        if "INFO" in line:
            log_count.update({"INFO": log_count["INFO"]+1})
        elif "WARNING" in line:
            log_count.update({"WARNING": log_count["WARNING"]+1})
        elif "ERROR" in line:
            log_count.update({"ERROR": log_count["ERROR"]+1})
        else:
            pass
    return log_count

def write_json(counts):
    with open("output.json", "w+") as json_file:
        json.dump(counts, json_file)
        print("Saved to output.json file..")

lines = read_logs()
counts = analyze(lines)
print(f"log counts are: ", counts)
write_json(counts)
