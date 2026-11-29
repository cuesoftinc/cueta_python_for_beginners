# Week 3 — Intro to ML: k-NN Classifier (From Scratch)

Implement a simple k-nearest neighbors classifier on a tiny 2D dataset.
Learn train/test split, distance, majority vote, and accuracy/confusion matrix.

Run:
    python run_tests.py

## A worked example

Each step below is a function you will write: step 1 is `euclid`, steps 2 and 3 are `knn_predict`, and the confusion matrix at the end is what `evaluate` returns. `train_test_split` supplies the points we hold back for testing.

A k-NN classifier labels a new point by asking which known points sit closest to it. We keep six labelled points and add one new point, `?`, at (4, 3).

```
7 | . . . . . . . .
6 | . . . . . B . .
5 | . . . . . . B .
4 | . . . . . . . .
3 | . . A . ? B . .
2 | . . . A . . . .
1 | . A . . . . . .
0 | . . . . . . . .
  +-----------------
    0 1 2 3 4 5 6 7
```

Before you read on, look at the picture and guess the label for `?`.

Step 1: measure the distance from `?` to every labelled point with `euclid`. For (5, 3) it is sqrt((5-4)² + (3-3)²) = 1.0.

Step 2: sort by distance and keep the first k = 3. These are the three nearest neighbors.

| Rank | Point  | Label | Distance to (4, 3) |
| ---- | ------ | ----- | ------------------ |
| 1    | (5, 3) | B     | 1.000              |
| 2    | (3, 2) | A     | 1.414              |
| 3    | (2, 3) | A     | 2.000              |
| 4    | (6, 5) | B     | 2.828              |
| 5    | (5, 6) | B     | 3.162              |
| 6    | (1, 1) | A     | 3.606              |

Step 3: count the labels among the top three, as `knn_predict` does.

| Label | Votes |
| ----- | ----- |
| A     | 2     |
| B     | 1     |

A wins, so the prediction for (4, 3) is `A`.

How k changes the result: with k = 1 the single nearest point is B, so the prediction is `B`; with k = 3 it is `A`; with k = 5 it is `B` again (3 votes to 2). A small k follows single points, and a larger k smooths them out, so we compare a few values of k with `evaluate`.

## Your turn

Before you open the answer, predict the label for a second new point at (5, 4) with k = 3. Use the picture, or measure each distance with `euclid`.

<details>
<summary>Answer</summary>

| Rank | Point  | Label | Distance to (5, 4) |
| ---- | ------ | ----- | ------------------ |
| 1    | (5, 3) | B     | 1.000              |
| 2    | (6, 5) | B     | 1.414              |
| 3    | (5, 6) | B     | 2.000              |

All three votes are B, so the prediction is `B`. A vote that is 3 to 0 is more convincing than the 2 to 1 vote for (4, 3).

</details>

## When the prediction is wrong

`evaluate` compares each prediction with the true label. Suppose we held back four points, and their true labels are known. We train on the six points above and predict each one with k = 3.

| Test point | True label | Predicted | Correct? |
| ---------- | ---------- | --------- | -------- |
| (4, 3)     | B          | A         | no       |
| (5, 4)     | B          | B         | yes      |
| (2, 2)     | A          | A         | yes      |
| (6, 4)     | B          | B         | yes      |

The confusion matrix counts each (true, predicted) pair. Rows are the true label and columns the predicted one:

| True \ Predicted | A | B |
| ---------------- | - | - |
| A                | 1 | 0 |
| B                | 1 | 2 |

The accuracy is 3 correct out of 4, which is 0.75. The single 1 in row B, column A is the error: the point (4, 3) is really B, but its nearest point, (5, 3), is outvoted by two A neighbors. Try k = 1 on (4, 3), and it is right.
