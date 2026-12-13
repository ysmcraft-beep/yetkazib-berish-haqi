try:
    xarid = float(input("Xarid summasini kiriting: "))
except ValueError:
    print("Xato: son kiriting.")
    raise SystemExit(1)

if xarid < 0:
    print("Xato: xarid summasi manfiy bo‘lishi mumkin emas.")
    raise SystemExit(1)

yetkazib_berish = 0 if xarid >= 100_000 else xarid * 0.10
jami = xarid + yetkazib_berish

if yetkazib_berish == 0:
    print("Yetkazib berish: bepul")
else:
    print(f"Yetkazib berish haqi: {yetkazib_berish:.2f}")
print(f"Jami to‘lov: {jami:.2f}")
