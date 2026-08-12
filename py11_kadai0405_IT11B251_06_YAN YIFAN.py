import random
while True:
  win=0
  lose=0
  cpu1=random.randint(0,2)
  print(cpu1)
  cpu2=random.randint(0,2)
  print(cpu2)
  user=int(input("手を選択（グー：０、チョキ：１、パー：２、９９：終了）："))
  if user==99:
    print("終わり！")
    break

  if user==cpu1 :
    pass
  elif user==0 and cpu1==1 or user==1 and cpu1==2 or user==2 and cpu1==0:
    win+=1
  else:
    lose+=1
  if user==cpu2:
     pass
  elif user==0 and cpu2==1 or user==1 and cpu2==2 or user==2 and cpu2==0:
     win+=1
  else:
     lose+=1
  
  if win==2:
    print("あなたの勝ち！")
  elif lose==2:
    print("あなたの負け！")
  else:
    print("引き分け")

