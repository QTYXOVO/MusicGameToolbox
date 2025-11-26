import json
import sys
import os

def main():
    # 获取用户输入的Arcaea版本号
    version = input("请输入Arcaea版本号（如：5.4）：").strip()
    if not version:
        print("错误：版本号不能为空")
        sys.exit(1)
    
    # 获取当前脚本所在目录
    script_dir = os.path.dirname(os.path.abspath(__file__))
    
    # 定义文件路径（使用相对路径）
    songlist_path = os.path.join(script_dir, "songlist.json")
    chart_constant_path = os.path.join(script_dir, "ChartConstant.json")
    output_path = os.path.join(script_dir, "SongsStructure.json")
    
    try:
        # 读取songlist.json
        with open(songlist_path, 'r', encoding='utf-8') as f:
            songlist_data = json.load(f)
        
        # 读取ChartConstant.json
        with open(chart_constant_path, 'r', encoding='utf-8') as f:
            chart_constant_data = json.load(f)
        
        # 构建结果结构
        result = {
            "version": version
        }
        
        # 遍历songlist中的歌曲
        for song in songlist_data["songs"]:
            song_id = song["id"]
            
            # 从songlist获取所需字段
            name = song["title_localized"]["en"] if "title_localized" in song and "en" in song["title_localized"] else ""
            artist = song["artist"] if "artist" in song else ""
            pack = song["set"] if "set" in song else ""
            
            # 构建歌曲结构，符合example.json格式
            song_structure = [{
                "name": name,
                "artist": artist,
                "pack": pack,
                "anotherName": {}
            }]
            
            # 添加到结果中
            result[song_id] = song_structure
        
        # 检查ChartConstant.json中的id是否都在songlist中
        chart_ids = set(chart_constant_data.keys())
        # 排除version字段，获取所有歌曲ID
        songlist_ids = set(result.keys()) - {"version"}
        
        missing_in_songlist = chart_ids - songlist_ids
        if missing_in_songlist:
            print(f"警告：以下ID在ChartConstant.json中存在，但在songlist.json中缺失：")
            for id in missing_in_songlist:
                print(f"  - {id}")
        
        missing_in_chart = songlist_ids - chart_ids
        if missing_in_chart:
            print(f"警告：以下ID在songlist.json中存在，但在ChartConstant.json中缺失：")
            for id in missing_in_chart:
                print(f"  - {id}")
        
        # 将结果保存到SongsStructure.json
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(result, f, ensure_ascii=False, indent=4)
        
        print(f"成功生成SongsStructure.json，版本号：{version}")
        # 计算处理的歌曲数量（排除version字段）
        song_count = len(set(result.keys()) - {'version'})
        print(f"共处理 {song_count} 首歌曲")
        if missing_in_songlist:
            print(f"ChartConstant.json中有 {len(missing_in_songlist)} 个ID在songlist.json中缺失")
        if missing_in_chart:
            print(f"songlist.json中有 {len(missing_in_chart)} 个ID在ChartConstant.json中缺失")
        
    except FileNotFoundError as e:
        print(f"错误：找不到文件 {e.filename}")
        sys.exit(1)
    except json.JSONDecodeError as e:
        print(f"错误：JSON文件解析失败 {e}")
        sys.exit(1)
    except Exception as e:
        print(f"错误：{e}")
        sys.exit(1)

if __name__ == "__main__":
    main()