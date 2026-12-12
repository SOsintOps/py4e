while True:
    line = input('> ')
    if line[0] == '#':
        continue
    if line == 'fatto':
        break
    print(line)
print('Fatto!')
