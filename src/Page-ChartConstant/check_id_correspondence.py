import json
import os

def check_id_correspondence():
    # 获取当前脚本所在目录
    script_dir = os.path.dirname(os.path.abspath(__file__))
    
    # 定义文件路径（使用相对路径）
    songlist_path = os.path.join(script_dir, "songlist.json")
    chart_constant_path = os.path.join(script_dir, "ChartConstant.json")
    
    try:
        # 读取songlist.json并提取所有ID
        with open(songlist_path, 'r', encoding='utf-8') as f:
            songlist_data = json.load(f)
        
        songlist_ids = set()
        for song in songlist_data["songs"]:
            songlist_ids.add(song["id"])
        
        # 读取ChartConstant.json并提取所有ID
        with open(chart_constant_path, 'r', encoding='utf-8') as f:
            chart_constant_data = json.load(f)
        
        chart_ids = set(chart_constant_data.keys())
        
        # 检查缺失的ID
        missing_in_chart = songlist_ids - chart_ids
        missing_in_songlist = chart_ids - songlist_ids
        
        # 输出结果
        print("=== ID对应关系检查结果 ===")
        print(f"songlist.json中的ID数量: {len(songlist_ids)}")
        print(f"ChartConstant.json中的ID数量: {len(chart_ids)}")
        
        if missing_in_chart:
            print(f"\n⚠️  以下ID在songlist.json中存在，但在ChartConstant.json中缺失 ({len(missing_in_chart)}个):")
            for song_id in sorted(missing_in_chart):
                print(f"  - {song_id}")
        else:
            print("\n✅ 所有songlist.json中的ID都存在于ChartConstant.json中")
        
        if missing_in_songlist:
            print(f"\n⚠️  以下ID在ChartConstant.json中存在，但在songlist.json中缺失 ({len(missing_in_songlist)}个):")
            for song_id in sorted(missing_in_songlist):
                print(f"  - {song_id}")
        else:
            print("\n✅ 所有ChartConstant.json中的ID都存在于songlist.json中")
        
        if not missing_in_chart and not missing_in_songlist:
            print("\n🎉 两个文件的ID完全对应！")
    
    except FileNotFoundError as e:
        print(f"错误：找不到文件 {e.filename}")
    except json.JSONDecodeError as e:
        print(f"错误：JSON文件解析失败 {e}")
    except Exception as e:
        print(f"错误：{e}")

if __name__ == "__main__":
    check_id_correspondence()