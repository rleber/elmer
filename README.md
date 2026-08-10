<!-- TODO: Complete information -->

# elmer

Elmer: Simple class for duck typing objects

## Description

This module allows you to check which basic Python class an object
appears to be most like, based on the behaviors it defines (i.e. duck
typing), rather than by its class.

## Getting Started

### Dependencies

None

### Installing

`pip install elmer`

### Usage

```
import elmer

a = "abddef"
print(elmer.Fudd.quacks_like(a)) # => "str"
```

### Executing program

The program has no executable

## Author

Richard LeBer  
richard.leber@gmail.com

## Version History

* 0.0.1
    * Initial Release

## License

This project is licensed under the MIT License - see the LICENSE.md file for details

For options, see [license.md](https://license.md/licenses/)
