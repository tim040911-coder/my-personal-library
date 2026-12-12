# 自己的藏書閣 — 個人書目分類與管理系統
import json
import os
from google import genai

DATA_FILE = "library_data.json"
EXPORT_FILE = "my_books.txt"
MODEL_NAME = "gemini-3.1-flash-lite"
API_KEY = os.environ.get("GEMINI_API_KEY", "")

client = genai.Client(api_key=API_KEY) if API_KEY else None

# 預設的 44 個分類與定義
DEFAULT_CATEGORIES = {
    "經典民族誌": "收錄人類學經典民族誌作品，重視田野調查、參與觀察、民族誌書寫，以及對特定社會、文化與群體生活的深入描寫。",
    "底層研究": "探討社會底層、弱勢群體及被邊緣化者的生活經驗，包含階級、貧窮、社會排除、非正式經濟及日常生存策略。",
    "勞動研究": "研究勞動者、工作及生產關係，包含勞動制度、工人階級、移工、勞動剝削、工作環境及非正式勞動。",
    "台灣思想": "探討台灣思想史、知識分子、思想運動及台灣社會中的政治、文化與哲學思潮。",
    "山岳文學": "收錄以山岳、登山、探險及自然環境為核心的文學與書寫，包含登山經驗、山林文化、人與自然的關係及山岳哲學。",
    "政治經濟學": "探討政治與經濟制度之間的關係，包含國家、市場、資本、階級、權力、資源分配及經濟制度的形成。",
    "民族國家": "研究民族、國家及國族認同的形成與發展，包含民族主義、國家建構、主權、邊界、公民身分及國族政治。",
    "自由": "探討自由的哲學、政治與社會意涵，包含個人自由、消極與積極自由、自由主義、自主性、權利及自由與權力的關係。",
    "Marxism": "以馬克思主義為核心，探討歷史唯物論、階級鬥爭、資本主義批判、剩餘價值、商品拜物教及生產關係。",
    "當代人類學": "收錄當代人類學理論及研究，包含全球化、跨國移動、物質文化、政治人類學、經濟人類學及當代民族誌。",
    "青年研究": "探討青年群體的社會位置、文化、認同及生活經驗，包含青年文化、世代關係、教育、就業、社會運動及青年政治。",
    "族群研究": "研究族群分類、族群認同、族群關係及族群邊界，包含族群政治、文化差異、原住民族、少數族群及族群建構。",
    "人類學大師理論": "收錄重要人類學家的經典理論與學術著作，探討人類學思想的發展、理論傳統及其對當代研究的影響。",
    "James Scott": "專門收錄 James C. Scott 的著作及相關研究，包含農民研究、弱者的武器、日常抵抗、國家視角、治理與支配。",
    "傅柯": "專門收錄 Michel Foucault 的著作及相關研究，包含權力／知識、規訓、治理術、生命政治、主體化及話語分析。",
    "性與女性": "探討性別、女性主義及性議題，包含性別建構、父權制度、女性經驗、性實踐、身體政治及性別權力關係。",
    "法哲與法社會": "探討法律的哲學基礎及法律與社會之間的關係，包含法理學、法律制度、法律人類學、法律社會學、正義與權利。",
    "報導研究": "收錄深度報導、調查報導及非虛構寫作，關注社會議題、新聞敘事、媒體再現、權力關係及被忽略的社會現象。",
    "東南亞": "研究東南亞地區的歷史、政治、社會與文化，包含印尼、馬來西亞、菲律賓、泰國、越南、緬甸、柬埔寨及新加坡等國家與區域。",
    "區域研究": "以特定地理區域為研究對象，結合歷史、政治、經濟、文化及社會等跨領域觀點，理解區域內部的發展與互動。",
    "歷史國族": "探討歷史書寫、集體記憶與國族認同的形成，包含歷史敘事、殖民歷史、民族主義、國族想像及歷史政治。",
    "現代性與後現代": "探討現代性及後現代性的思想與社會條件，包含理性化、啟蒙、工業化、現代社會、主體性、消費文化及後現代批判。",
    "後殖民與原住民": "探討殖民歷史、殖民權力及其延續性，包含後殖民理論、去殖民化、原住民族知識、土地權、文化認同及殖民治理。",
    "存在主義": "探討存在主義哲學及其核心問題，包含存在、自由、選擇、責任、荒謬、焦慮、死亡及個體如何賦予生命意義。",
    "生命政治與危脆性": "探討生命、身體及人口如何受到政治權力與制度治理，包含生命政治、生命權力、脆弱性、可哀悼性、死亡政治及生命價值。",
    "小說": "收錄各類小說作品，包含當代小說、歷史小說、社會寫實小說及具有哲學、政治或社會議題的虛構文學。",
    "經典文學": "收錄世界文學及各國文學史上的重要經典作品，重視文學傳統、文學史地位、思想內涵及文化影響。",
    "文化研究": "探討文化的生產、再現與權力關係，包含流行文化、媒體、次文化、身分認同、意識形態及文化政治。",
    "卡謬": "專門收錄 Albert Camus 的文學、哲學著作及相關研究，包含荒謬哲學、反抗、自由、死亡、存在及人的尊嚴。",
    "台灣歷史社會": "研究台灣的歷史發展與社會變遷，包含殖民歷史、戰後社會、地方社會、政治經濟、社會運動及台灣認同。",
    "詮釋學": "探討理解、解釋與意義形成的哲學問題，包含文本詮釋、歷史理解、語言、文化脈絡及詮釋循環。",
    "現象學": "探討意識、經驗及現象如何被感知與理解，包含生活世界、身體經驗、主體性、時間性、空間性及現象學方法。",
    "法蘭克福學派": "收錄法蘭克福學派及批判理論相關著作，包含工具理性、文化工業、意識形態、現代性批判、資本主義及社會解放。",
    "運動科學": "研究人體運動及身體活動的科學基礎，包含運動生理學、訓練方法、肌力與體能、運動營養、運動心理及戶外活動。",
    "新自由主義與資本主義": "探討新自由主義及當代資本主義的運作與轉變，包含市場化、私有化、全球資本流動、金融化、勞動彈性化及資本積累。",
    "中研院": "收錄中央研究院出版、研究或相關學術著作，作為機構與出版來源的專門整理分類。",
    "政治生態學": "探討環境、自然資源與政治經濟權力之間的關係，包含環境不平等、資源治理、生態危機、土地衝突及人與自然的互動。",
    "地景/地方/空間": "探討地景、地方與空間如何被社會、文化及政治力量建構，包含地方感、空間生產、地理想像、領域性及空間政治。",
    "後結構哲學": "探討後結構主義及相關哲學思想，包含語言、差異、解構、權力、主體性、知識建構及對固定本質與普遍真理的批判。",
    "德國觀念論": "收錄德國觀念論哲學及其相關研究，包含康德、費希特、謝林、黑格爾等哲學家的思想，以及主體性、理性、自由與精神哲學。",
    "生態學": "探討生態系統、生物與環境之間的關係，包含生態互動、生物多樣性、演化、生態保育、環境變遷及自然科學研究。",
    "當代社會學": "收錄當代社會學理論與實證研究，包含社會結構、制度、階級、全球化、社會變遷、現代社會及當代社會問題。",
    "社會學大師理論": "收錄重要社會學家的經典理論與學術著作，包含社會學思想史、理論傳統、社會結構、權力、資本及社會秩序。",
    "移動性與邊界政治": "探討人口、個人與群體跨越地理及政治邊界的移動，以及移動如何受到國家權力、法律制度與社會關係的形塑。包含跨國移動、移民、難民、移工、邊境治理、國籍與公民身分、國家主權、移動限制及跨境社會網絡。",
}


# 從 JSON 檔讀取資料；沒有檔案就用預設分類
def load_data():
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
            categories = data["categories"]
            library = data["library"]
            for name in categories:
                if name not in library:
                    library[name] = []
            return categories, library
        except Exception:
            print("讀取存檔失敗，將使用預設分類。")

    categories = DEFAULT_CATEGORIES.copy()
    library = {name: [] for name in categories}
    return categories, library


# 把分類與書庫寫回 JSON 檔
def save_data(categories, library):
    data = {"categories": categories, "library": library}
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


# 整理 AI 回傳文字前面可能帶有的符號或數字
def clean_name(text):
    text = text.strip()
    for prefix in ["- ", "* ", "• "]:
        if text.startswith(prefix):
            text = text[len(prefix):].strip()
    if len(text) >= 2 and text[0].isdigit() and text[1] in [".", "、", ")"]:
        text = text[2:].strip()
    return text.strip("*` ")


# 問 Gemini 推薦前 3 個最適合的現有分類
def ask_ai(title, author, categories):
    if client is None:
        print("未設定 GEMINI_API_KEY，將改為手動選擇分類。")
        return []
    category_text = "\n".join(
        [f"- {name}：{desc}" for name, desc in categories.items()]
    )
    author_text = author if author else "未提供"

    prompt = f"""
你是一位熟悉人文社會科學、民族誌與台灣研究的圖書分類助理。

請根據以下書籍資訊，了解這本書的實際內容與研究主題：
書名：{title}
作者：{author_text}

以下是本書目系統的分類及其定義：
{category_text}

分類規則：
1. 根據書籍實際內容、研究主題與核心概念進行判斷，不要只看書名關鍵字。
2. 必須參考各分類的定義，從上述「已經存在的分類名稱」選出最符合的前 3 個分類，由最適合排到第三適合。
3. 只能選擇上述已經存在的分類名稱，不能自己創造或修改分類名稱。
4. 如果無法確認書籍內容，請只回答「無法判斷」。

輸出格式（每行一個，最多 3 行，不要加多餘說明）：
分類名稱｜一句話簡短理由
"""

    try:
        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=prompt,
        )
        raw_text = response.text.strip()
    except Exception as e:
        print(f"呼叫 Gemini API 發生錯誤：{e}")
        return []

    if not raw_text or "無法判斷" in raw_text:
        return []

    results = []
    used = []
    for line in raw_text.splitlines():
        line = line.strip()
        if not line:
            continue

        if "｜" in line:
            parts = line.split("｜", 1)
            cat_name = clean_name(parts[0])
            reason = parts[1].strip()
        elif "|" in line:
            parts = line.split("|", 1)
            cat_name = clean_name(parts[0])
            reason = parts[1].strip()
        else:
            cat_name = clean_name(line)
            reason = "AI 未提供理由"

        # 檢查 AI 回傳的分類是否真的存在於設定中
        if cat_name in categories and cat_name not in used:
            results.append((cat_name, reason))
            used.append(cat_name)

        if len(results) == 3:
            break

    return results


# 列出分類讓使用者用編號或名稱挑選
def pick_category(categories):
    cat_list = list(categories.keys())
    print("\n--- 選擇分類 ---")
    for i, name in enumerate(cat_list, start=1):
        print(f"{i}. {name}")
    print("0. 取消")

    while True:
        choice = input("請輸入分類編號或名稱（0 取消）：").strip()
        if choice == "0" or choice == "":
            return None
        if choice in categories:
            return choice
        if choice.isdigit():
            num = int(choice)
            if 1 <= num <= len(cat_list):
                return cat_list[num - 1]
        print("輸入不正確，請重新輸入。")


# 統一顯示書名與作者的格式
def format_book(book):
    if book["author"]:
        return f"《{book['title']}》（{book['author']}）"
    return f"《{book['title']}》"


# 1. 新增書籍（AI 推薦 + 確認/換一個 + 手動選擇）
def add_book(categories, library):
    print("\n=== 新增書籍 ===")
    title = input("請輸入書名（按 Enter 取消）：").strip()
    if not title:
        print("已取消。")
        return

    author = input("請輸入作者（可按 Enter 跳過）：").strip()

    # 檢查書名是否已經存在
    for cat_name, books in library.items():
        for book in books:
            if book["title"].strip().lower() == title.lower():
                again = input(f"提醒：《{title}》已在「{cat_name}」中，確定還要新增嗎？(y/n)：").strip().lower()
                if again != "y":
                    print("已取消新增。")
                    return
                break

    print("正在請 AI 分析書籍內容並比對分類...")
    candidates = ask_ai(title, author, categories)

    if candidates:
        idx = 0
        while idx < len(candidates):
            cat_name, reason = candidates[idx]
            print(f"\n[AI 第 {idx + 1} 順位推薦] {cat_name}")
            print(f"分類定義：{categories[cat_name]}")
            print(f"推薦理由：{reason}")
            print("[1] 確認加入此分類  [2] 換一個推薦  [3] 自行選擇分類  [0] 取消")

            action = input("請選擇：").strip()
            if action == "1":
                library[cat_name].append({"title": title, "author": author})
                save_data(categories, library)
                print(f"已將 {format_book({'title': title, 'author': author})} 加入「{cat_name}」！")
                return
            elif action == "2":
                idx += 1
                if idx == len(candidates):
                    print("\nAI 的推薦都已經看過了。")
            elif action == "3":
                chosen = pick_category(categories)
                if chosen:
                    library[chosen].append({"title": title, "author": author})
                    save_data(categories, library)
                    print(f"已將 {format_book({'title': title, 'author': author})} 加入「{chosen}」！")
                else:
                    print("已取消。")
                return
            elif action == "0":
                print("已取消。")
                return
            else:
                print("請輸入 1、2、3 或 0。")

        use_manual = input("是否改為自行選擇分類？(y/n)：").strip().lower()
        if use_manual == "y":
            chosen = pick_category(categories)
            if chosen:
                library[chosen].append({"title": title, "author": author})
                save_data(categories, library)
                print(f"已將 {format_book({'title': title, 'author': author})} 加入「{chosen}」！")
                return
        print("已取消。")
        return

    print("AI 無法判斷這本書的分類，請手動選擇分類。")
    chosen = pick_category(categories)
    if chosen:
        library[chosen].append({"title": title, "author": author})
        save_data(categories, library)
        print(f"已將 {format_book({'title': title, 'author': author})} 加入「{chosen}」！")
    else:
        print("已取消。")


# 2. 管理書籍：刪除書籍或搬移到其他分類
def manage_books(categories, library):
    print("\n=== 管理書籍（刪除／搬移）===")
    non_empty = [name for name, books in library.items() if len(books) > 0]
    if not non_empty:
        print("目前書庫中沒有任何書籍。")
        return

    print("請先選擇要操作的分類：")
    for i, name in enumerate(non_empty, start=1):
        print(f"{i}. {name}（{len(library[name])} 本）")
    print("0. 取消")

    cat_choice = input("請輸入編號：").strip()
    if not cat_choice.isdigit():
        print("已取消。")
        return
    cat_num = int(cat_choice)
    if cat_num < 1 or cat_num > len(non_empty):
        print("已取消。")
        return

    source_cat = non_empty[cat_num - 1]
    books = library[source_cat]

    print(f"\n【{source_cat}】中的書籍：")
    for i, book in enumerate(books, start=1):
        print(f"{i}. {format_book(book)}")
    print("0. 取消")

    book_choice = input("請選擇要操作的書籍編號：").strip()
    if not book_choice.isdigit():
        print("已取消。")
        return
    book_num = int(book_choice)
    if book_num < 1 or book_num > len(books):
        print("已取消。")
        return

    target_book = books[book_num - 1]
    print(f"\n已選擇：{format_book(target_book)}")
    print("[1] 搬移到其他分類  [2] 刪除這本書  [0] 取消")
    action = input("請選擇：").strip()

    if action == "1":
        new_cat = pick_category(categories)
        if not new_cat:
            print("已取消搬移。")
            return
        if new_cat == source_cat:
            print("這本書原本就在這個分類中。")
            return
        moved_book = books.pop(book_num - 1)
        library[new_cat].append(moved_book)
        save_data(categories, library)
        print(f"已將 {format_book(moved_book)} 從「{source_cat}」搬移到「{new_cat}」！")
    elif action == "2":
        confirm = input(f"確定要刪除 {format_book(target_book)} 嗎？(y/n)：").strip().lower()
        if confirm == "y":
            removed = books.pop(book_num - 1)
            save_data(categories, library)
            print(f"已刪除 {format_book(removed)}。")
        else:
            print("已取消刪除。")


# 3. 管理分類：新增、修改定義、刪除分類
def manage_categories(categories, library):
    print("\n=== 管理分類（新增／修改／刪除）===")
    print("[1] 新增分類  [2] 修改分類定義  [3] 刪除分類  [0] 返回主選單")
    mode = input("請選擇：").strip()

    if mode == "1":
        name = input("請輸入新分類名稱（按 Enter 取消）：").strip()
        if not name:
            print("已取消。")
            return
        if name in categories:
            print(f"分類「{name}」已經存在。")
            return
        desc = input("請輸入這個分類的定義與關鍵字說明：").strip()
        if not desc:
            print("分類定義不能空白，已取消。")
            return
        categories[name] = desc
        library[name] = []
        save_data(categories, library)
        print(f"已新增分類「{name}」！")

    elif mode == "2":
        name = pick_category(categories)
        if not name:
            print("已取消。")
            return
        print(f"\n「{name}」目前的定義為：\n{categories[name]}")
        new_desc = input("請輸入新的定義（按 Enter 取消）：").strip()
        if not new_desc:
            print("已取消修改。")
            return
        categories[name] = new_desc
        save_data(categories, library)
        print(f"已更新分類「{name}」的定義！")

    elif mode == "3":
        if len(categories) <= 1:
            print("至少要保留一個分類，無法再刪除。")
            return

        name = pick_category(categories)
        if not name:
            print("已取消。")
            return

        books = library[name]
        if len(books) == 0:
            confirm = input(f"確定要刪除空分類「{name}」嗎？(y/n)：").strip().lower()
            if confirm == "y":
                del categories[name]
                del library[name]
                save_data(categories, library)
                print(f"已刪除分類「{name}」。")
            else:
                print("已取消刪除。")
        else:
            print(f"\n注意：分類「{name}」裡面還有 {len(books)} 本書！")
            print("[1] 先把裡面的書搬到其他分類，再刪除此分類")
            print("[2] 連同裡面的書一起刪除")
            print("[0] 取消")
            sub = input("請選擇：").strip()

            if sub == "1":
                print("請選擇要接收這些書的新分類：")
                target_cat = pick_category(categories)
                if not target_cat or target_cat == name:
                    print("目標分類無效，已取消刪除。")
                    return
                library[target_cat].extend(books)
                del categories[name]
                del library[name]
                save_data(categories, library)
                print(f"已將 {len(books)} 本書搬到「{target_cat}」，並刪除「{name}」。")
            elif sub == "2":
                confirm = input(f"確定要連同 {len(books)} 本書一起刪除嗎？(y/n)：").strip().lower()
                if confirm == "y":
                    del categories[name]
                    del library[name]
                    save_data(categories, library)
                    print(f"已刪除分類「{name}」及其中的所有書籍。")
                else:
                    print("已取消刪除。")
            else:
                print("已取消刪除。")


# 4. 查看書目
def view_library(categories, library):
    print("\n=== 查看書目 ===")
    total = sum(len(books) for books in library.values())
    if total == 0:
        print("目前書庫中還沒有任何書籍。")
        return

    print(f"目前共有 {total} 本藏書。")
    print("[1] 查看所有有書的分類  [2] 查看指定單一分類  [0] 返回主選單")
    mode = input("請選擇：").strip()

    if mode == "1":
        for name, books in library.items():
            if books:
                print(f"\n【{name}】（{len(books)} 本）")
                for i, book in enumerate(books, start=1):
                    print(f"  {i}. {format_book(book)}")
    elif mode == "2":
        chosen = pick_category(categories)
        if not chosen:
            return
        books = library[chosen]
        print(f"\n【{chosen}】（{len(books)} 本）")
        if not books:
            print("  （目前沒有書籍）")
        else:
            for i, book in enumerate(books, start=1):
                print(f"  {i}. {format_book(book)}")


# 5. 搜尋書籍
def search_books(library):
    print("\n=== 搜尋書籍 ===")
    keyword = input("請輸入關鍵字（書名、作者或分類，按 Enter 取消）：").strip()
    if not keyword:
        print("已取消。")
        return

    kw = keyword.lower()
    matches = []
    for cat_name, books in library.items():
        for book in books:
            if (
                kw in book["title"].lower()
                or kw in book["author"].lower()
                or kw in cat_name.lower()
            ):
                matches.append((cat_name, book))

    if not matches:
        print(f"找不到包含「{keyword}」的書籍。")
        return

    print(f"\n共找到 {len(matches)} 筆結果：")
    for i, (cat_name, book) in enumerate(matches, start=1):
        print(f"  {i}. {format_book(book)}  —  分類：{cat_name}")


# 6. 查看所有分類與定義
def view_categories(categories, library):
    print("\n=== 查看分類 ===")
    print(f"目前共有 {len(categories)} 個分類：\n")
    for i, (name, desc) in enumerate(categories.items(), start=1):
        count = len(library[name])
        print(f"{i}. {name}（目前 {count} 本）")
        print(f"   定義：{desc}")


# 7. 藏書統計與匯出書單（協助規劃書架空間）
def stats_and_export(categories, library):
    print("\n=== 藏書統計與匯出書單 ===")
    total = sum(len(books) for books in library.values())
    if total == 0:
        print("目前沒有藏書，無法統計或匯出。")
        return

    non_empty_items = [(name, books) for name, books in library.items() if len(books) > 0]
    sorted_items = sorted(non_empty_items, key=lambda item: len(item[1]), reverse=True)

    print(f"總藏書數：{total} 本")
    print(f"已有藏書的分類數：{len(non_empty_items)} / {len(categories)} 個")
    print("\n藏書量前 5 名分類（可作為書架空間規劃參考）：")
    for i, (name, books) in enumerate(sorted_items[:5], start=1):
        percent = round(len(books) / total * 100, 1)
        print(f"  {i}. {name}：{len(books)} 本（佔 {percent}%）")

    export = input(f"\n是否要將完整書單匯出成 {EXPORT_FILE}？(y/n)：").strip().lower()
    if export == "y":
        with open(EXPORT_FILE, "w", encoding="utf-8") as f:
            f.write("=== 自己的藏書閣 — 個人書單匯出 ===\n")
            f.write(f"總藏書數：{total} 本（分佈於 {len(non_empty_items)} 個分類）\n\n")
            for name, books in sorted_items:
                f.write(f"【{name}】（{len(books)} 本）\n")
                for i, book in enumerate(books, start=1):
                    f.write(f"  {i}. {format_book(book)}\n")
                f.write("\n")
        print(f"已匯出至 {EXPORT_FILE}！")


# 主程式選單
def main():
    print("========================================")
    print("      歡迎使用《自己的藏書閣》管理系統")
    print("========================================")

    categories, library = load_data()

    while True:
        print("\n---------- 主選單 ----------")
        print("1. 新增書籍 (Add a Book)")
        print("2. 管理書籍：刪除／搬移分類 (Manage Books)")
        print("3. 管理分類：新增／修改／刪除 (Manage Categories)")
        print("4. 查看書目 (View Library)")
        print("5. 搜尋書籍 (Search Books)")
        print("6. 查看分類 (View Categories)")
        print("7. 藏書統計與匯出書單 (Stats & Export)")
        print("8. 離開系統 (Exit)")

        choice = input("請輸入選項 (1-8)：").strip()

        if choice == "1":
            add_book(categories, library)
        elif choice == "2":
            manage_books(categories, library)
        elif choice == "3":
            manage_categories(categories, library)
        elif choice == "4":
            view_library(categories, library)
        elif choice == "5":
            search_books(library)
        elif choice == "6":
            view_categories(categories, library)
        elif choice == "7":
            stats_and_export(categories, library)
        elif choice == "8":
            print("感謝使用《自己的藏書閣》，再見！")
            break
        else:
            print("輸入無效，請輸入 1 到 8 之間的數字。")


main()
