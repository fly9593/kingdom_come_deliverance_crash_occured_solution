import os
import configparser
import re
import shutil
import sys
from pathlib import Path


def expand_env_vars(path):
    """展开路径中的环境变量"""
    # 先用 os.path.expandvars 展开环境变量
    expanded_path = os.path.expandvars(path)
    return expanded_path


def delete_shaders_files(shaders_dir):
    """删除shaders_dir路径下的所有文件及文件夹"""
    # 解析路径中的环境变量
    shaders_path = Path(shaders_dir)

    if not shaders_path.exists():
        print(f"警告：shaders目录不存在: {shaders_dir}")
        return

    # shaders目录必须以"shaders"结尾，如果不是，则返回
    if not shaders_path.name.endswith("shaders"):
        print(f"警告：shaders目录必须以'shaders'结尾: {shaders_dir}")
        return

    items_deleted = 0
    # 遍历目录中的所有项目（包括文件和子目录）
    for item_path in shaders_path.iterdir():
        try:
            if item_path.is_file():
                item_path.unlink()  # 删除文件
                print(f"已删除shaders文件: {item_path.name}")
            elif item_path.is_dir():
                shutil.rmtree(item_path)  # 删除整个目录树
                print(f"已删除shaders文件夹: {item_path.name}")
            items_deleted += 1
        except Exception as e:
            print(f"删除项目失败 {item_path.name}: {e}")

    print(f"共删除了 {items_deleted} 个shaders项目（文件/文件夹）")


def process_save_files(saves_dir, autosave_count, save_count):
    """处理saves_dir下的存档文件"""
    saves_path = Path(saves_dir)

    if not saves_path.exists():
        print(f"警告：存档目录不存在: {saves_dir}")
        return

    if autosave_count < 5:
        print(f"警告：autosave文件数量过少，请至少保留5个autosave文件: {autosave_count}")
        autosave_count = 5
    if save_count < 5:
        print(f"警告：save文件数量过少，请至少保留5个save文件: {save_count}")
        save_count = 5

    # 查找autosave文件 (格式: autosave{数字}.whs)
    autosave_pattern = r'autosave(\d+)\.whs'
    autosave_files = []

    # 查找save文件 (格式: save{数字}.whs)
    save_pattern = r'save(\d+)\.whs'
    save_files = []

    for file_path in saves_path.iterdir():
        if file_path.is_file() and file_path.suffix.lower() == '.whs':
            filename = file_path.name

            # 检查是否为autosave文件
            match = re.match(autosave_pattern, filename)
            if match:
                number = int(match.group(1))
                autosave_files.append((number, file_path))

            # 检查是否为save文件
            match = re.match(save_pattern, filename)
            if match:
                number = int(match.group(1))
                save_files.append((number, file_path))

    # 按数字排序
    autosave_files.sort(key=lambda x: x[0])
    save_files.sort(key=lambda x: x[0])

    # 处理autosave文件（如果数量超过限制，则删除数字较小的）
    if len(autosave_files) > autosave_count:
        files_to_delete = len(autosave_files) - autosave_count
        print(f"autosave文件数量: {len(autosave_files)}, 保留: {autosave_count}, 需要删除: {files_to_delete}")

        for i in range(files_to_delete):
            file_to_delete = autosave_files[i][1]
            try:
                file_to_delete.unlink()
                print(f"已删除autosave文件: {file_to_delete.name}")
            except Exception as e:
                print(f"删除autosave文件失败 {file_to_delete.name}: {e}")
    else:
        print(f"autosave文件数量: {len(autosave_files)}, 未超过限制 {autosave_count}")

    # 处理save文件（如果数量超过限制，则删除数字较小的）
    if len(save_files) > save_count:
        files_to_delete = len(save_files) - save_count
        print(f"save文件数量: {len(save_files)}, 保留: {save_count}, 需要删除: {files_to_delete}")

        for i in range(files_to_delete):
            file_to_delete = save_files[i][1]
            try:
                file_to_delete.unlink()
                print(f"已删除save文件: {file_to_delete.name}")
            except Exception as e:
                print(f"删除save文件失败 {file_to_delete.name}: {e}")
    else:
        print(f"save文件数量: {len(save_files)}, 未超过限制 {save_count}")


def main():
    """主函数"""
    # 读取配置文件，禁用插值以避免 % 符号被解释
    config = configparser.ConfigParser(interpolation=None)
    config.read('config.ini', encoding='utf-8')

    # 获取配置项
    saves_dir = config.get('common', 'saves_dir')
    shaders_dir = config.get('common', 'shaders_dir')
    delete_shaders = config.getboolean('common', 'delete_shaders', fallback=True)
    delete_saves = config.getboolean('common', 'delete_saves', fallback=False)
    autosave_count = config.getint('common', 'autosave_count', fallback=sys.maxsize)
    save_count = config.getint('common', 'save_count', fallback=sys.maxsize)

    # 解析路径中的环境变量
    saves_dir = expand_env_vars(saves_dir)
    shaders_dir = expand_env_vars(shaders_dir)

    print("开始处理文件...")
    print(f"shaders_dir: {shaders_dir}")
    print(f"saves_dir: {saves_dir}")
    print(f"delete_shaders: {delete_shaders}")
    print(f"delete_saves: {delete_saves}")
    print(f"autosave_count: {autosave_count}")
    print(f"save_count: {save_count}")

    # 删除shaders目录下的所有文件
    if delete_shaders:
        print("正在删除shaders目录下的所有文件...")
        delete_shaders_files(shaders_dir)

    # 处理saves目录下的存档文件
    if delete_saves:
        print("正在处理saves目录下的存档文件...")
        process_save_files(saves_dir, autosave_count, save_count)

    print("文件处理完成！")


if __name__ == '__main__':
    main()


