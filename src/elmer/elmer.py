"""
elmer.py

Dynamically determine "most like" basic class (for duck typing)
"""

"""
# Dynamic creation of "quacks_like_a..." class methods
# Version 1: Using class decorators

# Creates a set of dynamic quacks_like_a_<type> class methods 
def adds_quacks_like_methods(cls):
    for expected_quack in cls.quacks():
        def quack_like_template(obj):
            quack: str = cls.quacks_like(obj)
            return quack and quack == expected_quack
        quacks_like_method_name = f"quacks_like_a_{expected_quack}"
        setattr(cls, quacks_like_method_name, classmethod(quack_like_template))
    return cls

# Requires Fudd to be defined with
@adds_quacks_like_methods
class Fudd:
"""

"""
# Dynamic creation of "quacks_like_a..." class methods
# Version 2: Using a metaclass

class FuddMeta(type):
    def __getattr__(cls, name):
        if name.startswith("quacks_like_a_"):
            expected_quack = name[len("quacks_like_a_"):]
            def dynamic_quacks_like(obj):
                quack: str = cls.quacks_like(obj) # type: ignore
                return quack and quack == expected_quack
            return dynamic_quacks_like
        else:
            raise AttributeError(f"Class has no attribute '{name}')

# Requires Fudd to be defined with:
class Fudd(metaclass=FuddMeta):
"""

class Fudd:
    # These are in order of precedence, i.e. if there's any doubt, Fudd will
    # prefer to call an object a byte_array over a list
    # The definition of a sequence does not include str or bytes
    QUACK_DEFINITIONS = {
        "byte_array":     {"sequence": False, "str-ish": True},
        "bytes":          {"sequence": False, "str-ish": True},
        "tablib.Dataset": {"sequence": True,  "str-ish": False},
        "dict":           {"sequence": False, "str-ish": False},
        "list":           {"sequence": True,  "str-ish": False},
        "str":            {"sequence": False, "str-ish": True},
        "array":          {"sequence": True,  "str-ish": False},
        "numpy":          {"sequence": True,  "str-ish": False},
        "tuple":          {"sequence": True,  "str-ish": False},
        "stream":         {"sequence": False, "str-ish": False},
        "unknown":        {"sequence": False, "str-ish": False},
    }


    @classmethod
    def quacks(cls):
        return cls.QUACK_DEFINITIONS.keys()

    @classmethod
    def properties(cls, quack: str) -> dict | None:
        return cls.QUACK_DEFINITIONS.get(quack, None)

    @classmethod
    def understands(cls, quack: str) -> bool:
        return quack in cls.quacks()
    
    @classmethod
    def quacks_like(cls, obj):
        if hasattr(obj, "decode"): # Only byte objects define decode()
            if hasattr(obj, "__setitem__"): # Mutable?
                duck =  "byte_array"
            else:
                duck =  "bytes"
        elif hasattr(obj, "headers"): # Only tablib Datasets define headers()
            duck =  "tablib.Dataset"
        elif hasattr(obj, "keys"): # Only dicts define keys()
            duck =  "dict"
        elif hasattr(obj, "__getitem__"): # A sequecne of some kind
            if hasattr(obj, "__setitem__"): # Mutable?
                duck =  "list"
            elif hasattr(obj, "split"): # Only strings define split()
                duck =  "str"
            elif hasattr(obj, "typecode"): # Only arrays define typecode()
                duck =  "array"
            elif hasattr(obj, "dtype"): # Only numpy arrays define dtype()
                duck =  "numpy"
            else:
                duck =  "tuple"
        elif hasattr(obj, "writable"): # Only streams define writable()
            duck =  "stream"
        else:
            duck =  "unknown"

        # Sentry: Let's make sure QUAcK_DEFINITIONS[duck] is defined
        if not cls.understands(duck):
            raise NotImplementedError(f"Fudd.quacks_like({obj!r}) returns {duck!r}, whose properties are not defined.")

        return duck
        

    @classmethod
    def quacks_like_a_dict(cls, obj):
        """ Does it quack like a dict? """
        return cls.quacks_like(obj) == "dict"
        

    @classmethod
    def quacks_like_a_sequence(cls, obj):
        """ Does it quack like a sequence? (Excluding str) """
        obj_properties = cls.properties(cls.quacks_like(obj))
        return obj_properties and obj_properties["sequence"]
        

    @classmethod
    def quacks_str_ish(cls, obj):
        """ Does it quack like a str-ish class? """
        obj_properties = cls.properties(cls.quacks_like(obj))
        return obj_properties and obj_properties["str-ish"]


    @classmethod
    def quacks_like_a_str_or_sequence(cls, obj):
        """ Does it quack like a sequence? (Including str) """
        return cls.quacks_like_a_sequence(obj) or cls.quacks_str_ish(obj)
