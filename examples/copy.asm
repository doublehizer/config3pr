; Исходный массив по адресам 10–12.
LOADI r0, 17
STORE r0, 10
LOADI r0, 256
STORE r0, 11
LOADI r0, 511
STORE r0, 12

; Копирование в адреса 20–22 через регистр.
LOAD r1, 10
STORE r1, 20
LOAD r1, 11
STORE r1, 21
LOAD r1, 12
STORE r1, 22
