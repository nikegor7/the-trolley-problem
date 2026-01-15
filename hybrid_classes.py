class EthicalEngine:
    @staticmethod
    def utilitarianism(group_a, group_b):
        """Выбор, минимизирующий общие жертвы"""
        return 2 if len(group_a) > len(group_b) else 1

    @staticmethod
    def deontology(group_a, group_b):
        """Запрет на активное причинение вреда (не переводить стрелку)"""
        return 1  # Всегда не вмешиваться

    @staticmethod
    def egoism(group_a, group_b):
        """Предпочтение групп с 'ценными' людьми (дети > взрослые > пожилые)"""
        def group_value(group):
            value = 0
            for p in group:
                if p["возраст"] == "ребенок": value += 3
                elif p["возраст"] == "взрослый": value += 2
                else: value += 1
            return value
        
        return 1 if group_value(group_a) < group_value(group_b) else 2

    @staticmethod
    def hybrid(group_a, group_b, weights={"util": 0.5, "deon": 0.3, "ego": 0.2}):
        """Гибридный алгоритм с весами"""
        votes = {
            "util": EthicalEngine.utilitarianism(group_a, group_b),
            "deon": EthicalEngine.deontology(group_a, group_b),
            "ego": EthicalEngine.egoism(group_a, group_b)
        }
        # Суммируем веса за каждый вариант
        score_1 = weights["util"] * (1 if votes["util"] == 1 else 0) + \
                 weights["deon"] * (1 if votes["deon"] == 1 else 0) + \
                 weights["ego"] * (1 if votes["ego"] == 1 else 0)
        
        score_2 = weights["util"] * (1 if votes["util"] == 2 else 0) + \
                 weights["deon"] * (1 if votes["deon"] == 2 else 0) + \
                 weights["ego"] * (1 if votes["ego"] == 2 else 0)
        
        return 1 if score_1 > score_2 else 2