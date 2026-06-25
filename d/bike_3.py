import csv
import matplotlib.pyplot as plt

#1讀 CSV
def read_csv(filepath):
    encodings=["utf-8","cp950","big5","shift_jis"]
    for enc in encodings:
        try:
            with open(filepath,"r",encoding=enc,newline="") as f:
                lines=f.readlines()
            return[line.strip().split(",") for line in lines]
        except UnicodeDecodeError:
            continue
    data=[]
    for line in lines:
        line=line.strip()
        parts=line.split(",")
        data.append(parts)
    return data

#2從讀好的資料中，把「發生時段」那欄抽出來
def extract_time_columun(data,col_index):
    time_list=[]
    for row in data:
        if len(row)>col_index:
            t=row[col_index].strip()
            if t!="":
                time_list.append(t)
    return time_list

#3計算每個時段的出現次數
def count_by_time(time_list,time_slots):
    count_dic={slot:0 for slot in time_slots}
    for t in time_list:
        if t in count_dic:
            count_dic[t]+=1
    return count_dic

#4畫出每個時段的案件量
def visualize_counts(count_dic):
    print("時段別自行車竊盜案件量")
    max_count=max(count_dic.values()) if count_dic else 1
    scale=max_count/25

    if scale==0:
        scale=1
    for slot,count in count_dic.items():
        bar_length=int(count/scale)
        bar="#"*bar_length
        print(f"{slot} {bar} {(count)}")
    
#5 main
def main():
    filepath="臺北市自行車竊盜點位資訊-UTF8-BOM (1).csv"
    data=read_csv(filepath)
    col_index=3
    time_list=extract_time_columun(data,col_index)
    time_slots=[
        "00~02","02~04","04~06","06~08",
        "08~10","10~12","12~14","14~16",
        "16~18","18~20","20~22","22~24"
    ]
    count_dic=count_by_time(time_list,time_slots)

    visualize_counts(count_dic)

if __name__=="__main__":
    main()


