# Probability Calculator Implementation

## Technical Specification

Build a Probability Calculator Project

Suppose there is a hat containing 5 blue balls, 4 red balls, and 2 green balls. What is the probability that a random draw of 4 balls will contain at least 1 red ball and 2 green balls? While it would be possible to calculate the probability using advanced mathematics, an easier way is to write a program to perform a large number of experiments to estimate an approximate probability.

For this project, you will write a program to determine the approximate probability of drawing certain balls randomly from a hat.

### Hat Class

First, create a Hat class in main.py. The class should take a variable number of arguments that specify the number of balls of each color that are in the hat. For example, a class object could be created in any of these ways:

**Example Code:**

```python
hat1 = Hat(yellow=3, blue=2, green=6)
hat2 = Hat(red=5, orange=4)
hat3 = Hat(red=5, orange=4, black=1, blue=0, pink=2, striped=9)
```

A hat will always be created with at least one ball. The arguments passed into the hat object upon creation should be converted to a contents instance variable. contents should be a list of strings containing one item for each ball in the hat. Each item in the list should be a color name representing a single ball of that color. For example, if your hat is `{'red': 2, 'blue': 1}`, contents should be `['red', 'red', 'blue']`.

The Hat class should have a draw method that accepts an argument indicating the number of balls to draw from the hat. This method should remove balls at random from contents and return those balls as a list of strings. The balls should not go back into the hat during the draw, similar to an urn experiment without replacement. If the number of balls to draw exceeds the available quantity, return all the balls.

### Experiment Function

Next, create an experiment function in main.py (not inside the Hat class). This function should accept the following arguments:

- **hat**: A hat object containing balls that should be copied inside the function.
- **expected_balls**: An object indicating the exact group of balls to attempt to draw from the hat for the experiment. For example, to determine the probability of drawing 2 blue balls and 1 red ball from the hat, set expected_balls to `{'blue':2, 'red':1}`.
- **num_balls_drawn**: The number of balls to draw out of the hat in each experiment.
- **num_experiments**: The number of experiments to perform. (The more experiments performed, the more accurate the approximate probability will be.)

The experiment function should return a probability.

For example, if you want to determine the probability of getting at least two red balls and one green ball when you draw five balls from a hat containing six black, four red, and three green. To do this, you will perform N experiments, count how many times M you get at least two red balls and one green ball, and estimate the probability as M/N. Each experiment consists of starting with a hat containing the specified balls, drawing several balls, and checking if you got the balls you were attempting to draw.

**Example Code:**

```python
hat = Hat(black=6, red=4, green=3)
probability = experiment(hat=hat,
                  expected_balls={'red':2,'green':1},
                  num_balls_drawn=5,
                  num_experiments=2000)
```

The output would be something like this:

**Example Output:**

```
0.356
```

Since this is based on random draws, the probability will be slightly different each time the code is run.

**Hint**: Consider using the modules that are already imported at the top. Do not initialize random seed within the file.

## Task Description

The task is to implement a probability calculator using Monte Carlo simulation to estimate the probability of drawing specific combinations of colored balls from a hat. The implementation uses a `Hat` class to represent a collection of balls and an `experiment` function to perform repeated random draws and calculate probabilities.

### Requirements:
- Implement `Hat` class with:
  - Constructor that accepts variable keyword arguments for ball colors and counts
  - `contents` instance variable as a list of color strings
  - `draw()` method that randomly selects balls without replacement
  - Handle edge case when drawing more balls than available
- Implement `experiment()` function:
  - Accept hat object, expected balls, number of balls to draw, and number of experiments
  - Perform Monte Carlo simulation (repeated random experiments)
  - Count successful experiments (meeting expected criteria)
  - Calculate and return probability (successful / total experiments)
- Use Monte Carlo method:
  - Perform large number of random experiments
  - Estimate probability from experimental results
  - More experiments = more accurate results

### Example Usage:
- **Create hat**: `hat = Hat(black=6, red=4, green=3)`
- **Draw balls**: `hat.draw(5)` → returns list of 5 randomly selected balls
- **Run experiment**: `experiment(hat, {'red':2, 'green':1}, 5, 2000)` → returns probability
- **Result**: Probability value between 0.0 and 1.0 (e.g., 0.356)

## Implementation Description

The implementation uses Monte Carlo simulation to estimate probabilities through repeated random experiments:

### 1. **Hat Class Structure**

   ```python
   class Hat:
       def __init__(self, **balls):
           self.contents = []
           for color, count in balls.items():
               self.contents.extend([color] * count)
   ```
   - **Purpose**: Represents a hat containing colored balls
   - **`**balls`**: Variable keyword arguments (e.g., `red=5, blue=3`)
   - **Contents initialization**: Creates list with one entry per ball
   - **List structure**: Each ball is represented by its color name
   - **Example**: `Hat(red=2, blue=1)` → `['red', 'red', 'blue']`
   - **Benefits**: Flexible number of colors and counts

### 2. **Contents List Creation**

   ```python
   for color, count in balls.items():
       self.contents.extend([color] * count)
   ```
   - **Purpose**: Build list of all balls in the hat
   - **`balls.items()`**: Iterates through color-count pairs
   - **`[color] * count`**: Creates list with `count` copies of color name
   - **`extend()`**: Adds all balls of this color to contents
   - **Result**: Flat list with all balls (e.g., `['red', 'red', 'blue', 'blue', 'blue']`)

### 3. **Draw Method**

   ```python
   def draw(self, num_balls):
       if num_balls >= len(self.contents):
           drawn = self.contents.copy()
           self.contents.clear()
           return drawn
       drawn = []
       for _ in range(num_balls):
           index = random.randint(0, len(self.contents) - 1)
           drawn.append(self.contents.pop(index))
       return drawn
   ```
   - **Purpose**: Randomly draws balls from hat without replacement
   - **Edge case handling**: If drawing all or more balls than available
     - Returns copy of all remaining balls
     - Clears hat contents
   - **Random selection**:
     - `random.randint(0, len(self.contents) - 1)`: Random index
     - `self.contents.pop(index)`: Removes and returns ball at index
     - Adds to `drawn` list
   - **Without replacement**: Balls are removed from hat (not returned)
   - **Returns**: List of drawn ball colors

### 4. **Experiment Function Structure**

   ```python
   def experiment(hat, expected_balls, num_balls_drawn, num_experiments):
       successful_experiments = 0
       for _ in range(num_experiments):
           # Perform experiment
       return successful_experiments / num_experiments
   ```
   - **Purpose**: Performs Monte Carlo simulation to estimate probability
   - **Parameters**:
     - `hat`: Hat object with balls
     - `expected_balls`: Dictionary of required colors and counts
     - `num_balls_drawn`: Number of balls to draw per experiment
     - `num_experiments`: Number of experiments to perform
   - **Returns**: Probability (float between 0.0 and 1.0)

### 5. **Monte Carlo Simulation Loop**

   ```python
   for _ in range(num_experiments):
       hat_copy = copy.deepcopy(hat)
       drawn_balls = hat_copy.draw(num_balls_drawn)
   ```
   - **Purpose**: Performs repeated random experiments
   - **Deep copy**: `copy.deepcopy(hat)` creates independent copy
   - **Why deep copy**: Each experiment needs fresh hat (original unchanged)
   - **Draw balls**: Randomly draws specified number of balls
   - **Independent experiments**: Each experiment is independent

### 6. **Count Drawn Balls**

   ```python
   drawn_dict = {}
   for ball in drawn_balls:
       drawn_dict[ball] = drawn_dict.get(ball, 0) + 1
   ```
   - **Purpose**: Counts how many of each color were drawn
   - **Dictionary**: Maps color → count
   - **`get()` method**: Returns 0 if color not in dictionary
   - **Increment**: Adds 1 to count for each ball
   - **Example**: `['red', 'red', 'blue']` → `{'red': 2, 'blue': 1}`

### 7. **Check Success Condition**

   ```python
   success = True
   for color, required_count in expected_balls.items():
       if drawn_dict.get(color, 0) < required_count:
           success = False
           break
   ```
   - **Purpose**: Checks if drawn balls meet expected criteria
   - **Logic**: For each required color:
     - Gets actual count from `drawn_dict` (0 if not present)
     - Compares with required count
     - If actual < required: experiment fails
   - **Early exit**: `break` when condition fails
   - **Success**: All required colors have sufficient counts

### 8. **Count Successful Experiments**

   ```python
   if success:
       successful_experiments += 1
   ```
   - **Purpose**: Increments counter when experiment succeeds
   - **Accumulation**: Tracks total successful experiments

### 9. **Calculate Probability**

   ```python
   return successful_experiments / num_experiments
   ```
   - **Purpose**: Calculates probability from experimental results
   - **Formula**: P = successful_experiments / total_experiments
   - **Result**: Probability between 0.0 and 1.0
   - **Example**: 712 successes / 2000 experiments = 0.356

### 10. **Key Features**

   - **Monte Carlo Simulation**:
     - Performs large number of random experiments
     - Estimates probability from experimental frequency
     - More experiments = more accurate results
   
   - **Sampling Without Replacement**:
     - Balls removed from hat when drawn
     - Each ball can only be drawn once per experiment
     - Simulates real-world urn experiment
   
   - **Deep Copying**:
     - Each experiment uses independent hat copy
     - Original hat remains unchanged
   - **Allows multiple experiments on same hat**
   
   - **Flexible Input**:
     - Variable number of colors via `**kwargs`
     - Any color names and counts
   - **Dictionary-based expected balls**

### 11. **Monte Carlo Method Explained**

   **Concept**:
   - Instead of calculating exact probability mathematically
   - Perform many random experiments
   - Count how many times desired outcome occurs
   - Estimate probability as: successes / total experiments
   
   **Why Use It**:
   - Complex probability calculations can be difficult
   - Monte Carlo provides approximate answer
   - Easy to implement programmatically
   - Accuracy improves with more experiments
   
   **Example**:
   - Want: Probability of drawing 2 red, 1 green from 5 balls
   - Perform 2000 random experiments
   - Count how many times we get at least 2 red and 1 green
   - If 712 successes: probability ≈ 712/2000 = 0.356

### 12. **Example Walkthrough**

   ```python
   hat = Hat(black=6, red=4, green=3)
   probability = experiment(hat=hat,
                            expected_balls={'red':2, 'green':1},
                            num_balls_drawn=5,
                            num_experiments=2000)
   ```
   
   **Step-by-step**:
   1. **Create hat**: Contains 6 black, 4 red, 3 green balls (13 total)
   2. **Run 2000 experiments**:
      - Each experiment: copy hat, draw 5 balls
      - Check if drawn balls contain at least 2 red and 1 green
      - Count successful experiments
   3. **Calculate**: successful_experiments / 2000
   4. **Result**: e.g., 0.356 (35.6% probability)

   **Single Experiment Example**:
   - Draw 5 balls: `['black', 'red', 'red', 'green', 'black']`
   - Count: `{'black': 2, 'red': 2, 'green': 1}`
   - Check: red ≥ 2? ✓, green ≥ 1? ✓
   - Result: Success!

### 13. **Edge Cases Handled**

   - **Drawing all balls**: Returns all remaining balls, clears hat
   - **Drawing more than available**: Returns all balls
   - **Empty expected_balls**: Always succeeds (no requirements)
   - **Color not in hat**: Count is 0, fails if required
   - **Zero experiments**: Would cause division by zero (not handled)

### 14. **Python Features Demonstrated**

   - **Variable Keyword Arguments**: `**kwargs` for flexible input
   - **List Operations**: `extend()`, `pop()`, `copy()`
   - **Dictionary Operations**: `get()`, `items()`
   - **Random Module**: `random.randint()` for random selection
   - **Copy Module**: `copy.deepcopy()` for independent copies
   - **List Comprehensions**: Efficient list creation
   - **Monte Carlo Simulation**: Statistical estimation method

### 15. **Mathematical Concepts**

   **Probability**:
   - P(event) = number of favorable outcomes / total outcomes
   - Estimated as: P ≈ successful_experiments / total_experiments
   
   **Sampling Without Replacement**:
   - Each draw reduces available balls
   - Probability changes with each draw
   - More complex than sampling with replacement
   
   **Law of Large Numbers**:
   - More experiments → more accurate estimate
   - As experiments → ∞, estimate → true probability

### 16. **Performance Considerations**

   - **Number of experiments**: More experiments = better accuracy but slower
   - **Deep copying**: Creates new hat for each experiment (memory intensive)
   - **Random selection**: `pop()` is O(n), could be optimized
   - **Typical usage**: 1000-10000 experiments for good accuracy

### 17. **Usage Examples**

   **Example 1: Simple probability**
   ```python
   hat = Hat(red=5, blue=4, green=2)
   prob = experiment(hat, {'red':1, 'green':2}, 4, 1000)
   # Probability of drawing at least 1 red and 2 green from 4 balls
   ```

   **Example 2: Multiple colors**
   ```python
   hat = Hat(yellow=3, blue=2, green=6)
   prob = experiment(hat, {'blue':2, 'green':1}, 5, 5000)
   # Probability of drawing at least 2 blue and 1 green from 5 balls
   ```

   **Example 3: High accuracy**
   ```python
   hat = Hat(red=5, orange=4, black=1, blue=0, pink=2, striped=9)
   prob = experiment(hat, {'red':2, 'striped':3}, 6, 10000)
   # More experiments = more accurate result
   ```

This implementation demonstrates the use of:
- **Classes and Objects**: Hat class with methods
- **Variable Arguments**: `**kwargs` for flexible initialization
- **Random Selection**: Random sampling without replacement
- **Monte Carlo Simulation**: Statistical probability estimation
- **Deep Copying**: Independent experiment copies
- **Dictionary Operations**: Counting and checking conditions
- **List Operations**: Building and modifying lists
- **Statistical Methods**: Experimental probability calculation

