stack = []
postfix = "23+"

for ch in postfix:
    if ch.isdigit():
        stack.append(int(ch))
    else:
        b = stack.pop()
        a = stack.pop()
        if ch == '+':
            stack.append(a + b)

print("Result:", stack[0])
