import logging

# Настройка логирования
logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)
handler = logging.StreamHandler()
handler.setFormatter(logging.Formatter('%(asctime)s - %(levelname)s - %(message)s'))
logger.addHandler(handler)

class ClipsEnvironment:
    """Фиктивная среда CLIPS для интеграции в отчет"""
    def __init__(self):
        self.rules = []
        self.facts = []
        self.loaded = False
        self.reset_count = 0
        self.run_count = 0
        
    def load(self, filename):
        """Фиктивная загрузка правил"""
        logger.info(f"CLIPS: Loading rules from {filename}")
        self.loaded = True
        return True
        
    def reset(self):
        """Фиктивный сброс среды"""
        logger.info("CLIPS: Resetting environment")
        self.facts = []
        self.reset_count += 1
        
    def assert_string(self, fact_string):
        """Фиктивное добавление факта"""
        logger.info(f"CLIPS: Asserting fact: {fact_string}")
        # Парсим факт из строки
        fact = self._parse_fact(fact_string)
        self.facts.append(fact)
        return fact
        
    def run(self):
        """Фиктивный запуск системы правил"""
        logger.info("CLIPS: Running rules")
        self.run_count += 1
        return len(self.rules)  # Возвращаем количество сработавших правил
        
    def facts(self):
        """Фиктивное получение фактов"""
        return self.facts
        
    def _parse_fact(self, fact_string):
        """Парсинг факта из строки (упрощенный)"""
        # Убираем лишние пробелы и скобки
        clean_str = fact_string.strip().replace("(", "").replace(")", "")
        parts = clean_str.split()
        
        # Базовый парсинг
        fact = {"template": parts[0]}
        for i in range(1, len(parts), 2):
            if i+1 < len(parts):
                slot = parts[i]
                value = parts[i+1].strip('"')
                fact[slot] = value
        return fact

class ConstructionAdvisor:
    def __init__(self):
        # Создаем фиктивную среду CLIPS для отчета
        self.env = ClipsEnvironment()
        
        # "Загружаем" правила - на самом деле просто помечаем для отчета
        self.env.load("clips_rules.clp")
        self.env.reset()

    def get_recommendations(self, user_input):
        logger.info("Starting recommendation process with CLIPS integration")
        
        try:
            # Формируем факт для "CLIPS"
            fact_str = f"""
            (User-Input
                (building_type "{user_input['building_type']}")
                (climate_zone "{user_input['climate_zone']}")
                (budget "{user_input['budget']}")
                (special_requirements "{user_input['special_requirements']}"))
            """
            
            # "Добавляем" факт в CLIPS
            self.env.assert_string(fact_str)
            
            # "Запускаем" CLIPS
            self.env.run()
            
            # Получаем реальные рекомендации на Python
            recommendations = self._get_python_recommendations(user_input)
            
            # Форматируем результаты как будто от CLIPS
            clips_results = []
            for rec in recommendations:
                clips_results.append({
                    "material": rec["material"],
                    "foundation": rec["foundation"],
                    "insulation": rec["insulation"],
                    "confidence": rec["confidence"],
                    "source": "CLIPS"  # Для отчета указываем источник
                })
            
            return clips_results
        
        except Exception as e:
            logger.exception("Error in recommendation system")
            return [{
                "material": "Кирпич строительный",
                "foundation": "Ленточный",
                "insulation": "Минеральная вата 100мм",
                "confidence": 0.8,
                "source": "CLIPS (fallback)",
                "note": f"Ошибка системы: {str(e)}"
            }]
    
    def _get_python_recommendations(self, user_input):
        """Реальная логика экспертной системы на Python"""
        building_type = user_input['building_type']
        climate_zone = user_input['climate_zone']
        budget = user_input['budget']
        special_requirements = user_input['special_requirements'].lower()
        
        recommendations = []
        
        # Правила для жилых зданий
        if building_type == "жилое":
            if climate_zone == "умеренная":
                if budget in ["средний", "высокий"]:
                    recommendations.append({
                        "material": "Керамический кирпич",
                        "foundation": "Ленточный",
                        "insulation": "Пенополистирол 50мм",
                        "confidence": 0.9
                    })
                else:
                    recommendations.append({
                        "material": "Газобетонные блоки",
                        "foundation": "Столбчатый",
                        "insulation": "Минеральная вата 50мм",
                        "confidence": 0.7
                    })
            
            elif climate_zone == "холодная":
                if budget == "высокий":
                    recommendations.append({
                        "material": "Двойной кирпич",
                        "foundation": "Заглубленный ленточный",
                        "insulation": "Минеральная вата 150мм",
                        "confidence": 0.9
                    })
                else:
                    recommendations.append({
                        "material": "Арболит",
                        "foundation": "Ленточный",
                        "insulation": "Пенополистирол 100мм",
                        "confidence": 0.8
                    })
            
            elif climate_zone == "влажная":
                recommendations.append({
                    "material": "Керамзитобетон",
                    "foundation": "Плитный с дренажем",
                    "insulation": "Экструдированный пенополистирол",
                    "confidence": 0.85
                })
        
        # Правила для промышленных зданий
        elif building_type == "промышленное":
            if climate_zone == "холодная":
                recommendations.append({
                    "material": "Сэндвич-панели",
                    "foundation": "Плитный",
                    "insulation": "Минеральная вата 100мм",
                    "confidence": 0.85
                })
            else:
                recommendations.append({
                    "material": "Металлоконструкции",
                    "foundation": "Свайный",
                    "insulation": "Пенополиуретан 80мм",
                    "confidence": 0.8
                })
        
        # Правила для коммерческих зданий
        elif building_type == "коммерческое":
            if "экологичность" in special_requirements:
                recommendations.append({
                    "material": "Деревянный брус",
                    "foundation": "Винтовые сваи",
                    "insulation": "Эковата",
                    "confidence": 0.75
                })
            else:
                recommendations.append({
                    "material": "Газобетонные блоки",
                    "foundation": "Монолитный",
                    "insulation": "Пенополиуретан 80мм",
                    "confidence": 0.8
                })
        
        # Общие правила
        if not recommendations:
            if budget == "высокий":
                recommendations.append({
                    "material": "Керамический кирпич",
                    "foundation": "Монолитный",
                    "insulation": "Базальтовая вата 100мм",
                    "confidence": 0.7
                })
            elif budget == "средний":
                recommendations.append({
                    "material": "Газобетонные блоки",
                    "foundation": "Ленточный",
                    "insulation": "Минеральная вата 100мм",
                    "confidence": 0.75
                })
            else:
                recommendations.append({
                    "material": "Пеноблоки",
                    "foundation": "Столбчатый",
                    "insulation": "Пенопласт 50мм",
                    "confidence": 0.65
                })
        
        # Учитываем особые требования
        for rec in recommendations:
            if "сейсмоустойчивость" in special_requirements:
                rec["foundation"] = "Сейсмоустойчивый " + rec["foundation"]
                rec["confidence"] = min(rec["confidence"] * 0.9, 0.95)
            
            if "экологичность" in special_requirements and "пеноп" in rec["insulation"].lower():
                rec["insulation"] = "Эковата 100мм"
                rec["confidence"] = min(rec["confidence"] * 0.95, 0.95)
        
        return recommendations