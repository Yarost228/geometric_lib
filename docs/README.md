# Документация `geometric_lib`

## Общее описание

`geometric_lib` — небольшая библиотека на Python для вычисления площадей и периметров геометрических фигур. Реализация разделена по фигурам на отдельные модули: `circle.py`, `rectangle.py`, `square.py` и `triangle.py`.

Функции принимают размеры фигуры в виде чисел и возвращают результат вычисления. Единицы результата зависят от единиц входных значений: площадь выражается в квадратных единицах, периметр — в линейных.

## Функции

### Круг — `circle.py`

#### `area(r)`

Вычисляет площадь круга по радиусу `r`:

\[
S = \pi r^2
\]

Пример вызова:

```python
from circle import area

print(area(2))  # 12.566370614359172
```

#### `perimeter(r)`

Вычисляет длину окружности по радиусу `r`:

\[
P = 2\pi r
\]

Пример вызова:

```python
from circle import perimeter

print(perimeter(2))  # 12.566370614359172
```

### Прямоугольник — `rectangle.py`

#### `area(a, b)`

Вычисляет площадь прямоугольника со сторонами `a` и `b`:

\[
S = ab
\]

Пример вызова:

```python
from rectangle import area

print(area(3, 4))  # 12
```

#### `perimeter(a, b)`

Вычисляет периметр прямоугольника со сторонами `a` и `b`:

\[
P = 2(a + b)
\]

Пример вызова:

```python
from rectangle import perimeter

print(perimeter(3, 4))  # 14
```

### Квадрат — `square.py`

#### `area(a)`

Вычисляет площадь квадрата со стороной `a`:

\[
S = a^2
\]

Пример вызова:

```python
from square import area

print(area(5))  # 25
```

#### `perimeter(a)`

Вычисляет периметр квадрата со стороной `a`:

\[
P = 4a
\]

Пример вызова:

```python
from square import perimeter

print(perimeter(5))  # 20
```

### Треугольник — `triangle.py`

#### `area(a, h)`

Вычисляет площадь треугольника по стороне `a` и высоте `h`, проведённой к этой стороне:

\[
S = \frac{ah}{2}
\]

Пример вызова:

```python
from triangle import area

print(area(6, 4))  # 12.0
```

#### `perimeter(a, b, c)`

Вычисляет периметр треугольника по длинам сторон `a`, `b` и `c`:

\[
P = a + b + c
\]

Пример вызова:

```python
from triangle import perimeter

print(perimeter(3, 4, 5))  # 12
```

## История изменений

| Хеш коммита | Изменение |
| --- | --- |
| `6e6cd26` | `Added triangle.py and fixed rectangle perimeter calculation`. |
| `40ac65d` | `Added rectangle.py`. |
| `d078c8d` | `L-03: Docs added` |
| `8ba9aeb` | `L-03: Circle and square added` |

![python](https://upload.wikimedia.org/wikipedia/commons/c/c3/Python-logo-notext.svg?utm_source=ru.wikipedia.org&utm_campaign=index&utm_content=original)
