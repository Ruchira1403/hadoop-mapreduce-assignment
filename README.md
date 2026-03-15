# Movie Review Emotion Analysis using Hadoop MapReduce

## Dataset

This project uses the Movie Reviews and Emotion Dataset obtained from Kaggle.

## Objective

The objective of this project is to analyze emotional trends in movie reviews using the Hadoop MapReduce framework.

## Environment Setup

Hadoop was installed locally and configured in pseudo-distributed mode.

## Files

mapper.py – extracts emotions from dataset
reducer.py – aggregates counts of emotions

## Running the MapReduce Job

Upload dataset to HDFS:

hdfs dfs -mkdir /input
hdfs dfs -put dataset.csv /input

Run Hadoop Streaming job:

hadoop jar $HADOOP_HOME/share/hadoop/tools/lib/hadoop-streaming.jar \
-input input\Movies_Reviews_modified_version1.csv \
-output /output \
-mapper mapper.py \
-reducer reducer.py

View results:

hdfs dfs -cat /output/part-00000

## Output

The output displays the total number of reviews associated with each emotion.

Example:

happy 45000
sad 21000
anger 9000
fear 7000
