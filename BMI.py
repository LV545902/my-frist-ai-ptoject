#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
BMI指数计算程序
BMI = 体重(kg) / 身高(m)的平方
体重分类标准：
- 偏瘦：BMI < 18.5
- 正常：18.5 <= BMI < 24
- 超重：24 <= BMI < 28
- 肥胖：BMI >= 28
"""

def calculate_bmi(weight, height):
    """
    计算BMI指数
    
    参数:
    weight: 体重，单位为千克(kg)
    height: 身高，单位为米(m)
    
    返回:
    bmi: BMI指数，保留两位小数
    """
    if height <= 0:
        raise ValueError("身高必须大于0")
    bmi = weight / (height ** 2)
    return round(bmi, 2)

def get_weight_category(bmi):
    """
    根据BMI指数获取体重分类
    
    参数:
    bmi: BMI指数
    
    返回:
    category: 体重分类
    """
    if bmi < 18.5:
        return "偏瘦"
    elif 18.5 <= bmi < 24:
        return "正常"
    elif 24 <= bmi < 28:
        return "超重"
    else:
        return "肥胖"

def main():
    """
    主函数，获取用户输入并计算BMI
    """
    print("欢迎使用BMI指数计算程序")
    print("=" * 30)
    
    try:
        # 获取用户输入
        weight = float(input("请输入您的体重(kg): "))
        height = float(input("请输入您的身高(m): "))
        
        # 计算BMI
        bmi = calculate_bmi(weight, height)
        
        # 获取体重分类
        category = get_weight_category(bmi)
        
        # 输出结果
        print("=" * 30)
        print(f"您的体重: {weight} kg")
        print(f"您的身高: {height} m")
        print(f"您的BMI指数: {bmi}")
        print(f"体重分类: {category}")
        print("=" * 30)
        
    except ValueError as e:
        print(f"输入错误: {e}")
    except Exception as e:
        print(f"发生错误: {e}")

if __name__ == "__main__":
    main()