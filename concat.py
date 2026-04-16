import os
import glob

raw_dir = r"c:\01_An je Hyun\02_잡다한 거\Antigravity_WorkFile\위키에이전트\00_Raw"
output = r"c:\01_An je Hyun\02_잡다한 거\Antigravity_WorkFile\위키에이전트\all_texts.txt"

topics = ['블렌더_공부자료', '섭페_공부자료', '언리얼엔진_공부자료', '프리미어프로_공부자료', '개인공부']

with open(output, "w", encoding="utf-8") as out:
    for topic in topics:
        out.write(f"\n======================\nTOPIC: {topic}\n======================\n")
        files = glob.glob(os.path.join(raw_dir, topic, "*.txt"))
        for f in files:
            out.write(f"\n--- DATE/SOURCE: {os.path.basename(f)} ---\n")
            try:
                with open(f, "r", encoding="utf-8") as infile:
                    out.write(infile.read())
            except Exception as e:
                out.write(f"Error reading {f}: {e}")
            out.write("\n")

print("Concatenation complete.")
