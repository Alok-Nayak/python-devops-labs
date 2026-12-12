import json

class LogAnalyzer:

    """_summary_
    class has 2 things
    data members(variables) and member functions(functions or self)
    """

    def __init__(self, file_name, output_file):
        self.file_name = file_name
        self.output_file = output_file
        pass

    def read_logs(self):
        with open(self.file_name, "r") as file:
            return file.readlines()  #This readlines gives output in alist format

    def analyze_lines(self):
        log_count={
            "INFO": 0,
            "WARNING": 0,
            "ERROR": 0
            }
        lines = self.read_logs()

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

    def write_json(self, count):
        with open(self.output_file, "w+") as json_file:
            json.dump(count, json_file)

log1 = LogAnalyzer("app2.log", "log_report2.json")
log_count = log1.analyze_lines()
log1.write_json(log_count)