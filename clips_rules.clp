; Экспертная система для ОАО "Красносельскстройматериалы"
; Правила подбора строительных материалов

(deftemplate User-Input
    (slot building_type)    ; Тип здания: жилое, промышленное, коммерческое
    (slot climate_zone)     ; Климатическая зона: умеренная, холодная, влажная
    (slot budget)           ; Бюджет: низкий, средний, высокий
    (slot special_requirements)) ; Особые требования

(deftemplate Recommendation
    (slot material)         ; Рекомендуемый материал
    (slot foundation)       ; Тип фундамента
    (slot insulation)       ; Утеплитель
    (slot confidence))      ; Уверенность системы (0.0-1.0)

; Правило для жилых зданий в умеренном климате
(defrule жилое-умеренный-бюджет
    (User-Input 
        (building_type "жилое")
        (climate_zone "умеренная")
        (budget ?budget&"средний"|"высокий"))
    =>
    (assert (Recommendation
        (material "Керамический кирпич")
        (foundation "Ленточный")
        (insulation "Пенополистирол 50мм")
        (confidence 0.9)))

; Правило для промышленных зданий в холодном климате
(defrule промышленное-холодная
    (User-Input 
        (building_type "промышленное")
        (climate_zone "холодная"))
    =>
    (assert (Recommendation
        (material "Сэндвич-панели")
        (foundation "Плитный")
        (insulation "Минеральная вата 100мм")
        (confidence 0.85)))

; Правило для коммерческих зданий с требованием экологичности
(defrule коммерческое-экологичное
    (User-Input 
        (building_type "коммерческое")
        (special_requirements ?req&"экологичность"))
    =>
    (assert (Recommendation
        (material "Деревянный брус")
        (foundation "Винтовые сваи")
        (insulation "Эковата")
        (confidence 0.75)))

; Общее правило по умолчанию
(defrule default-recommendation
    (User-Input)
    =>
    (assert (Recommendation
        (material "Кирпич строительный")
        (foundation "Ленточный")
        (insulation "Минеральная вата 100мм")
        (confidence 0.7))))