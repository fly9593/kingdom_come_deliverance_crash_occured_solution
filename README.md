# 说明
用于解决天国拯救2启动时的 Crash occured 问题  
按照网上找到的解决方案，需要删除着色器缓存，同时如果存档数量大于500(存疑)，还需要删除一部分存档  
config.ini是配置文件  
请手动修改其中的saves_dir和shaders_dir为实际的存档/着色器文件路径 
路径中可以包含环境变量，例如:  
%USERNAME%:用户名  
%USERPROFILE%:用户主目录路径  

此外delete_saves默认为false，即默认不删除存档  
如果需要删除过多的存档，请手动修改为true  