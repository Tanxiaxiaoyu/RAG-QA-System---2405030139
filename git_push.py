import subprocess
import os

def find_git():
    locations = [
        "C:\\Program Files\\Git\\bin\\git.exe",
        "C:\\Program Files (x86)\\Git\\bin\\git.exe",
        os.path.join(os.environ.get('USERPROFILE', ''), 'AppData', 'Local', 'Programs', 'Git', 'bin', 'git.exe')
    ]
    for loc in locations:
        if os.path.exists(loc):
            return loc
    return None

def run_git_command(git_path, args, cwd):
    try:
        result = subprocess.run([git_path] + args, cwd=cwd, capture_output=True, text=True)
        return result.stdout.strip(), result.stderr.strip(), result.returncode
    except Exception as e:
        return "", str(e), 1

def main():
    print("=" * 50)
    print("推送代码到GitHub仓库")
    print("=" * 50)
    
    git_path = find_git()
    if not git_path:
        print("❌ 未找到Git，请先安装Git")
        print("请从 https://git-scm.com/download/win 下载安装")
        input("按回车键退出...")
        return
    
    print(f"✅ 找到Git: {git_path}")
    
    repo_dir = r"c:\Users\Administrator\Documents\trae_projects\1"
    os.chdir(repo_dir)
    
    print("\n1. 初始化Git仓库...")
    stdout, stderr, code = run_git_command(git_path, ["init"], repo_dir)
    if code == 0:
        print("✅ 仓库初始化成功")
    else:
        print(f"❌ 初始化失败: {stderr}")
    
    print("\n2. 添加所有文件...")
    stdout, stderr, code = run_git_command(git_path, ["add", "."], repo_dir)
    if code == 0:
        print("✅ 文件添加成功")
    else:
        print(f"❌ 添加失败: {stderr}")
    
    print("\n3. 提交代码...")
    stdout, stderr, code = run_git_command(git_path, ["commit", "-m", "Initial commit: RAG问答系统完整代码"], repo_dir)
    if code == 0:
        print("✅ 提交成功")
    else:
        print(f"❌ 提交失败: {stderr}")
    
    print("\n4. 添加远程仓库...")
    stdout, stderr, code = run_git_command(git_path, ["remote", "add", "origin", "https://github.com/Tanxiaxiaoyu/RAG-QA-System---2405030139.git"], repo_dir)
    if code == 0:
        print("✅ 远程仓库添加成功")
    else:
        print(f"❌ 添加远程仓库失败: {stderr}")
    
    print("\n5. 推送代码...")
    stdout, stderr, code = run_git_command(git_path, ["push", "-u", "origin", "main"], repo_dir)
    if code == 0:
        print("✅ 推送成功！")
        print("请访问: https://github.com/Tanxiaxiaoyu/RAG-QA-System---2405030139")
    else:
        print(f"❌ 推送失败: {stderr}")
        print("\n💡 提示：如果提示认证失败，请确保已登录GitHub或使用Personal Access Token")
    
    input("\n按回车键退出...")

if __name__ == "__main__":
    main()
