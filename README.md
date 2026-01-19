# 说明
用于解决天国拯救2启动时的 Crash occured 问题  
按照网上找到的解决方案，需要删除着色器缓存，同时如果存档数量大于500(具体数量存疑)，还需要删除一部分存档  
config.ini是配置文件  
请手动修改其中的saves_dir和shaders_dir为实际的存档/着色器文件路径 
路径中可以包含环境变量，例如:  
%USERNAME%:用户名  
%USERPROFILE%:用户主目录路径  

此外delete_saves默认为false，即默认不删除存档  
如果需要删除过多的存档，请手动修改为true  
存档分为手动存档和自动存档，格式分别是save{序号}.whs和autosave{序号}.whs  
删除存档时，会根据配置文件中的save_count和autosave_count，删除多余的存档，先删除序号最小的存档。  
为了安全性考虑，最少保留5个手动存档和5个自动存档，配置文件中的shaders_dir必须以"shaders"结尾。  