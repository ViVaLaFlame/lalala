from hexlet import fs

def dfs_stats(node):
  print(fs.get_name(node))

  if fs.is_file(node):
    return (1, 0)

  children = fs.get_children(node)

  if not children:
    return (1, 0)

  sizes = []
  heights = []

  for child in children:
    size, height = dfs_stats(child)
    sizes.append(size)
    heights.append(height)

  total_size = 1 + sum(sizes)
  total_height = 1 + max(heights)

  return (total_size, total_height)


tree = fs.mkdir('/', [
    fs.mkdir('etc', [
        fs.mkfile('bashrc'), 
        fs.mkfile('consul.cfg'),
    ]),
    fs.mkfile('hexletrc'),
    fs.mkdir('bin', [
        fs.mkfile('ls'), 
        fs.mkfile('cat')
    ]),
])

print(f"Результат: {dfs_stats(tree)}")