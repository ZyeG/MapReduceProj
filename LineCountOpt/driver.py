#!/usr/bin/env python3
# cat shakespeare.txt |python3 mapper.py |sort |python3 reducer.py
# run script with `python3 driver.py`
import subprocess
import time
import os

input_path = "/a1/shakespeare.txt"  # hdfs input file
output_path = "/a1/outputLCpy_opt"         # hdfs output directory
result_file = "line_count_result.txt"
hadoop_streaming_jar = "/opt/homebrew/Cellar/hadoop/3.4.1/libexec/share/hadoop/tools/lib/hadoop-streaming-3.4.1.jar"

# rm if previous output at hdfs
subprocess.run(f"hadoop fs -rm -r -f {output_path}", shell=True, check=True)

# run job
start = time.time()
hadoop_cmd = f"""
hadoop jar {hadoop_streaming_jar} \
    -file mapper.py -mapper mapper.py \
    -file reducer.py -reducer reducer.py \
    -input {input_path} \
    -output {output_path}
"""
subprocess.run(hadoop_cmd, shell=True, check=True)

end = time.time()
duration = end - start

# get output to local, add exec time
subprocess.run(f"hadoop fs -getmerge {output_path} linecount_output.txt", shell=True, check=True)
with open("linecount_output.txt", "a") as f:
    f.write(f"\nExecution time: {duration:.2f} seconds\n")