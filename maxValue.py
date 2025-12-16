import math
import os
import random
import re
import sys

def getMaxValue(arr):
  arr.sort()
  current=1
  for i in range(1,len(arr)):
    if arr[i]>=current[i]:
      current+=1
  return current
if __name__=='__main__':
  fptr=open(os.environ['OUTPUT_PATH'],'w')
  arr_count=int(input().strip())
  arr=[]
  for _ in range(arr_count):
    arr_item=int(input().strip())
    arr.append(arr_item)
  result=getMaxValue(arr)
  fptr.write(str(result)+"\n")
  fptr.close()
