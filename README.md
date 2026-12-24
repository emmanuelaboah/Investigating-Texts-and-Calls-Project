# Investigating call and text records

An early Python project from the [Udacity Data Structures and Algorithms Nanodegree](https://www.udacity.com/course/nd256). Five exercises use a September 2016 sample to explore how lists, dictionaries and sets change the cost of answering questions about records.

| Script | Question |
| --- | --- |
| [Task 0](Task0.py) | Which records open the text log and close the call log? |
| [Task 1](Task1.py) | How many distinct numbers appear across both logs? |
| [Task 2](Task2.py) | Which number accumulates the most call time? |
| [Task 3](Task3.py) | Which codes receive calls from Bangalore? |
| [Task 4](Task4.py) | Which numbers only make outgoing calls? |

## Input and output

Task 3 reads `calls.csv` from the working directory. The other scripts read both `texts.csv` and `calls.csv`. Each row has sender, recipient and timestamp. Calls add a duration in seconds. The scripts can print individual identifiers. Use synthetic records for shared examples and screenshots.

[Runtime analysis](Analysis_file.txt) covers all five implementations. An outgoing-only number is a candidate for further inspection. The observed pattern alone cannot establish the caller's intent.

## Run the examples

From the repository root, run the tests with Python 3.12. Each script runs in a temporary directory with synthetic inputs. The tests leave the original files untouched.

```sh
python -m unittest -v test_tasks
```

In the [example](test_tasks.py), three calls start at a Bangalore fixed line. One ends at another Bangalore fixed line, giving **33.33%**. A call in the opposite direction does not count toward either total. Task 3 extracts the destination codes and calculates the percentage in a single pass.
