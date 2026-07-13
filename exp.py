def f(x=[]):
    print(f"Before: {id(x)} -> {x}")
    x.append(1)
    print(f"After : {id(x)} -> {x}")
    print("-" * 30)

f()
f()
f()