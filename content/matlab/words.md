Words the MATLAB lessons use again and again. Every lesson shows these meanings on hover; a lesson's own Chapter 0 wins.

| Term | Meaning |
|---|---|
| **MATLAB** | a language and program for working with numbers and tables |
| **Octave** | a free program that runs most MATLAB code |
| **scalar** | a single value, which is a 1-by-1 array |
| **vector** | a list of values: an array with one row or one column |
| **row vector** | an array with one row: `[1 2 3]` |
| **column vector** | an array with one column: `[1; 2; 3]` |
| **matrix**, **matrices** | values in rows and columns |
| **array** | values in a grid; in MATLAB every value is one |
| **element** | one value in an array |
| **index**, **indices** | the position number of an element, counted from 1 |
| **subscript** | the position in the brackets, as in `v(2)` |
| **linear index** | one number for a position in a matrix, counted down each column |
| **logical indexing** | picking elements with an array of true and false |
| **logical array**, **logical mask** | an array of true and false |
| **colon operator** | `:`, which makes a range, `1:5`, or means "all of them" |
| **element-wise** | done on each pair of elements, with a dot: `.*` |
| **transpose** | turn rows into columns: `A'` |
| **vectorised**, **vectorisation** | written for the whole array at once instead of as a loop |
| **implicit expansion** | stretching a row or column by itself to fit a matrix |
| **preallocate** | make an array at its full size before filling it |
| **cell array** | an array whose elements can be of different kinds, in `{ }` |
| **character array**, **char array** | text stored as a row of characters: `'abc'` |
| **struct** | one value with named fields |
| **table** | named columns of equal height, each of its own type |
| **datetime** | the type for dates and times |
| **categorical** | the type for values from a fixed set, such as small, medium and large |
| **missing value** | a gap in the data, such as `NaN` |
| **standard deviation** | how far the values are spread around their average |
| **median** | the middle value when the values are in order |
| **outlier** | a value far away from the others |
| **script** | a file of commands that run one after another |
| **function handle** | a function stored in a variable: `@sin` |
| **anonymous function** | a small function in one line: `@(x) x.^2` |
| **workspace** | the variables that exist now |
| **regular expression** | a small language for describing patterns in text |

| Name | What it means |
|---|---|
| `NaN` | "not a number": marks a missing or impossible value |
| `end` | inside brackets, the last position; otherwise closes a block |
| `:` | makes a range, or means "all of them" |
| `;` | at the end of a line, hides the result; in `[ ]`, starts a new row |
| `.*` | multiplies element by element |
| `./` | divides element by element |
| `.^` | raises each element to a power |
| `~` | not |
| `size` | the number of rows and columns |
| `numel` | the number of elements |
| `length` | the longest side of an array |
| `zeros` | makes an array of zeros |
| `ones` | makes an array of ones |
| `sum` | adds up each column |
| `mean` | the average of each column |
| `find` | the positions of the true elements |
| `isnan` | true where a value is `NaN` |
| `cellfun` | runs a function on each cell |
| `arrayfun` | runs a function on each element |
| `readtable` | reads a file into a table |
