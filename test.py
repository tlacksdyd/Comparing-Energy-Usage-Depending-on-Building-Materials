import itertools

# 자재별 밀도 (kg/m^3)와 내재 에너지 (MJ/kg)
materials = {
    "glass": {"density": 2500, "embodied_energy": 20},  # 유리
    "concrete": {"density": 2400, "embodied_energy": 1.0},  # 콘크리트
    "aluminum": {"density": 2700, "embodied_energy": 175},  # 알루미늄
    "brick": {"density": 1800, "embodied_energy": 4.0}  # 벽돌
}

# 건물 부피 (m^3)
building_volume = 100000  # 부피는 건물의 크기에 따라 조정 가능

def calculate(material, volume):
    """
    주어진 자재와 건물 부피로 총 에너지 사용량을 계산
    :param material: 자재 이름 (glass, concrete, aluminum, brick)
    :param volume: 건물 부피 (m^3)
    :return: 총 에너지 사용량 (MJ)
    """
    density = materials[material]["density"]  # 자재 밀도
    embodied_energy = materials[material]["embodied_energy"]  # 자재 내재 에너지
    
    # 총 질량 (kg)
    total_mass = density * volume
    
    # 총 에너지 사용량 (MJ)
    total_energy = total_mass * embodied_energy
    return total_energy

def combination(material1, material2, volume):
    """
    두 자재를 다양한 비율로 조합하여 총 에너지 사용량을 계산
    :param material1: 첫 번째 자재 이름
    :param material2: 두 번째 자재 이름
    :param volume: 건물 부피 (m^3)
    :return: 각 비율별 총 에너지 사용량 (dict)
    """
    results = {}
    for ratio in range(0, 101, 10):  # 0%부터 100%까지 10% 단위로 비율 설정
        ratio1 = ratio / 100  # material1의 비율
        ratio2 = 1 - ratio1  # material2의 비율
        volume1 = volume * ratio1
        volume2 = volume * ratio2
        energy1 = calculate(material1, volume1)
        energy2 = calculate(material2, volume2)
        total_energy = energy1 + energy2
        results[ratio] = total_energy
    return results

# 모든 자재 조합 생성
material_combinations = list(itertools.combinations(materials.keys(), 2))

# 각 조합의 에너지 소비량 계산
combination_results = {}
for material1, material2 in material_combinations:
    combination_results[(material1, material2)] = combination(material1, material2, building_volume)

# 최적 조합(최소 에너지 사용량) 찾기
optimal_combination = None
optimal_energy = float('inf')
optimal_ratio = None

for (material1, material2), energy_dict in combination_results.items():
    for ratio, energy in energy_dict.items():
        # 유리 비율이 10%에서 30% 사이일 때만 고려
        if material1 == "glass" or material2 == "glass":
            if 10 <= ratio <= 30:
                # 유리의 비율에 따라 가산점 부여 (유리 비율이 클수록 가산점 추가)
                bonus = ratio  # 유리의 비율만큼 가산점 부여 (비율이 높을수록 점수 증가)
                total_energy_with_bonus = energy - bonus  # 가산점을 제외한 총 에너지
                
                # 가산점을 반영한 에너지 사용량으로 최적 조합 계산
                if total_energy_with_bonus < optimal_energy:
                    optimal_energy = total_energy_with_bonus
                    optimal_combination = (material1, material2)
                    optimal_ratio = ratio

# 결과 출력
if optimal_combination:
    print("건물 부피: {} m^3".format(building_volume))
    print("최적의 자재 조합: {} + {} ({}% : {}%)".format(
        optimal_combination[0].capitalize(), 
        optimal_combination[1].capitalize(), 
        optimal_ratio, 
        100 - optimal_ratio
    ))
    print("최소 에너지 사용량: {:.2f} MJ (가산점 반영)".format(optimal_energy))
else:
    print("유리가 10%에서 30% 사이로 포함된 최적 조합을 찾을 수 없습니다.")

# 모든 조합의 결과 출력
print("\n모든 자재 조합의 에너지 사용량:")
for (material1, material2), energy_dict in combination_results.items():
    print("{} + {}:".format(material1.capitalize(), material2.capitalize()))
    for ratio, energy in energy_dict.items():
        print("  {}% : {:.2f} MJ".format(ratio, energy))
