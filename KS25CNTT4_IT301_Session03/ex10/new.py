def format_money(amount):
    
    if amount < 0:
        return "-" + format_money(-amount)

    if amount < 1000:
        return str(amount)

    leading = format_money(amount // 1000)
    
    trailing = str(amount%1000).zfill(3)
    print(trailing)

    return leading + "." + trailing

print(format_money(1002000))
