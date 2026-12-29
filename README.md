# python-operators

Three small Python programs I wrote while learning numeric operators and operator precedence.

| Project | File | Level | What it practices |
|---|---|---|---|
| 🧮 Mini Calculator | [miniCalculator.py](miniCalculator.py) | Very easy | All seven numeric operators |
| 🌡️ Temperature Converter | [temperatureConverter.py](temperatureConverter.py) | Easy | Operator precedence, parentheses |
| 🚌 School Trip | [schoolTrip.py](schoolTrip.py) | Medium | `//` and solving a problem in steps |

## How to Run

You only need Python 3. There is nothing else to install. Download the project and open its folder:

```
git clone https://github.com/yusif9999/python-operators.git
cd python-operators
```

Then run any of the files:

```
python miniCalculator.py
python temperatureConverter.py
python schoolTrip.py
```

The programs do not ask for any input. To try other numbers, change the values at the top of the file and run it again.

## Projects

### 🧮 Mini Calculator

Uses all seven numeric operators on the numbers 17 and 5. The program prints only the results, in this order:

| Operator | Name | Expression | Result |
|---|---|---|---|
| `+` | Addition | `17 + 5` | `22` |
| `-` | Subtraction | `17 - 5` | `12` |
| `*` | Multiplication | `17 * 5` | `85` |
| `/` | Division | `17 / 5` | `3.4` |
| `//` | Floor division | `17 // 5` | `3` |
| `%` | Modulo (remainder) | `17 % 5` | `2` |
| `**` | Exponentiation (power) | `17 ** 5` | `1419857` |

**What I learned:** `/` always gives a `float`, even when the numbers divide evenly. For example, `10 / 5` is `2.0`.

### 🌡️ Temperature Converter

Converts temperatures between Celsius, Fahrenheit, and Kelvin.

| Conversion | Formula | Example |
|---|---|---|
| Celsius to Fahrenheit | `celsius * 9 / 5 + 32` | 25 °C = 77 °F |
| Celsius to Kelvin | `celsius + 273.15` | 25 °C = 298.15 K |
| Fahrenheit to Celsius | `(fahrenheit - 32) * 5 / 9` | 50 °F = 10 °C |

The program prints the Celsius and Fahrenheit results rounded to whole numbers.

**What I learned:** Parentheses change the result. Without them, Python calculates `32 * 5 / 9` first, and 50 °F becomes about 32.22 °C instead of 10 °C.

### 🚌 School Trip

Plans the cost of a museum trip for 47 students and 3 teachers. The students share the total cost.

- A minibus has 14 seats and costs 1750 TL to rent.
- A museum ticket costs 85.5 TL per person, including the teachers.

| Result | Value |
|---|---|
| Minibuses needed | 4 |
| Empty seats | 6 |
| Minibus rental cost | 7000 TL |
| Ticket cost | 4275.0 TL |
| Total cost | 11275.0 TL |
| Price per student | 239.89 TL |

The first two lines of the output, `-8` and `3`, are steps of the calculation: 3 full minibuses leave 8 people without a seat, so one more minibus is needed.

**What I learned:** `//` always rounds down, so `50 // 14` gives `3`. To give everyone a seat, the number of minibuses has to be rounded up.
## Operator Precedence

Python calculates in this order:

| Order | Operators |
|---|---|
| 1 | `()` |
| 2 | `**` |
| 3 | `*` `/` `//` `%` |
| 4 | `+` `-` |

For example, `3 + 5 * 2` is `13`, but `(3 + 5) * 2` is `16`.
