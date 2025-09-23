import math
from PIL import Image, ImageDraw, ImageFont

DMC_PALETTE = {
    'blanc': {'name': 'White', 'rgb': (255, 255, 255)},
    '150': {'name': 'Dusty Rose-Ultra VY DK', 'rgb': (171, 2, 73)},
    '151': {'name': 'Dusty Rose-VY LT', 'rgb': (240, 222, 215)},
    '152': {'name': 'Shell Pink-MD LT', 'rgb': (224, 174, 170)},
    '153': {'name': 'Violet-VY LT', 'rgb': (230, 204, 217)},
    '154': {'name': 'Grape-VY DK', 'rgb': (88, 24, 69)},
    '155': {'name': 'Blue Violet-MD LT', 'rgb': (161, 156, 189)},
    '156': {'name': 'Blue Violet-MD LT', 'rgb': (161, 156, 189)},
    '157': {'name': 'Cornflower Blue-VY LT', 'rgb': (187, 208, 218)},
    '158': {'name': 'Cornflower Blue-MD VY DK', 'rgb': (76, 101, 131)},
    '159': {'name': 'Blue Gray-LT', 'rgb': (199, 202, 216)},
    '160': {'name': 'Blue Gray-MD', 'rgb': (153, 159, 177)},
    '161': {'name': 'Blue Gray', 'rgb': (125, 134, 155)},
    '162': {'name': 'Blue Gray-Ultra VY LT', 'rgb': (223, 230, 237)},
    '163': {'name': 'Celadon Green-MD', 'rgb': (79, 102, 86)},
    '164': {'name': 'Forest Green-LT', 'rgb': (200, 216, 184)},
    '165': {'name': 'Moss Green-VY LT', 'rgb': (239, 244, 167)},
    '166': {'name': 'Moss Green-MD LT', 'rgb': (192, 200, 64)},
    '167': {'name': 'Yellow Beige-VY DK', 'rgb': (181, 134, 64)},
    '168': {'name': 'Pewter-VY LT', 'rgb': (209, 209, 209)},
    '169': {'name': 'Pewter-LT', 'rgb': (132, 132, 132)},
    '208': {'name': 'Lavender-VY DK', 'rgb': (148, 91, 128)},
    '209': {'name': 'Lavender-DK', 'rgb': (206, 148, 186)},
    '211': {'name': 'Lavender-LT', 'rgb': (231, 207, 223)},
    '221': {'name': 'Shell Pink-VY DK', 'rgb': (134, 48, 87)},
    '223': {'name': 'Shell Pink-LT', 'rgb': (204, 119, 128)},
    '224': {'name': 'Shell Pink-VY LT', 'rgb': (237, 203, 203)},
    '225': {'name': 'Shell Pink-Ultra VY LT', 'rgb': (255, 235, 238)},
    '300': {'name': 'Mahogany-VY DK', 'rgb': (143, 57, 38)},
    '301': {'name': 'Mahogany-MD', 'rgb': (209, 102, 84)},
    '304': {'name': 'Christmas Red-MD', 'rgb': (187, 31, 75)},
    '307': {'name': 'Lemon', 'rgb': (253, 237, 84)},
    '309': {'name': 'Rose-DP', 'rgb': (231, 18, 97)},
    '310': {'name': 'Black', 'rgb': (0, 0, 0)},
    '311': {'name': 'Navy Blue-MD', 'rgb': (0, 79, 97)},
    '312': {'name': 'Navy Blue-LT', 'rgb': (53, 90, 131)},
    '315': {'name': 'Antique Mauve-VY DK', 'rgb': (129, 72, 105)},
    '316': {'name': 'Antique Mauve-MD', 'rgb': (183, 125, 155)},
    '317': {'name': 'Pewter Gray', 'rgb': (108, 108, 108)},
    '318': {'name': 'Steel Gray-LT', 'rgb': (171, 171, 171)},
    '319': {'name': 'Pistachio Green-VY DK', 'rgb': (32, 95, 46)},
    '320': {'name': 'Pistachio Green-MD', 'rgb': (105, 136, 90)},
    '321': {'name': 'Christmas Red', 'rgb': (231, 18, 97)},
    '322': {'name': 'Navy Blue-VY LT', 'rgb': (90, 143, 184)},
    '326': {'name': 'Rose-VY DP', 'rgb': (185, 28, 84)},
    '327': {'name': 'Antique Violet-VY DK', 'rgb': (99, 24, 136)},
    '333': {'name': 'Blue Violet-VY DK', 'rgb': (92, 84, 156)},
    '334': {'name': 'Baby Blue-MD', 'rgb': (115, 140, 170)},
    '335': {'name': 'Rose', 'rgb': (238, 84, 136)},
    '336': {'name': 'Navy Blue', 'rgb': (37, 73, 103)},
    '340': {'name': 'Blue Violet-MD', 'rgb': (173, 167, 199)},
    '341': {'name': 'Blue Violet-LT', 'rgb': (187, 208, 218)},
    '347': {'name': 'Salmon-VY DK', 'rgb': (191, 39, 43)},
    '349': {'name': 'Coral-DK', 'rgb': (210, 15, 57)},
    '350': {'name': 'Coral-MD', 'rgb': (227, 109, 109)},
    '351': {'name': 'Coral', 'rgb': (233, 138, 125)},
    '352': {'name': 'Coral-LT', 'rgb': (253, 179, 152)},
    '353': {'name': 'Peach', 'rgb': (254, 206, 177)},
    '355': {'name': 'Terra Cotta-DK', 'rgb': (152, 63, 51)},
    '356': {'name': 'Terra Cotta-MD', 'rgb': (237, 134, 115)},
    '367': {'name': 'Pistachio Green-DK', 'rgb': (97, 122, 82)},
    '368': {'name': 'Pistachio Green-LT', 'rgb': (166, 194, 152)},
    '369': {'name': 'Pistachio Green-VY LT', 'rgb': (215, 237, 204)},
    '370': {'name': 'Mustard-MD', 'rgb': (184, 138, 59)},
    '371': {'name': 'Mustard', 'rgb': (191, 156, 71)},
    '372': {'name': 'Mustard-LT', 'rgb': (204, 183, 132)},
    '400': {'name': 'Mahogany-DK', 'rgb': (143, 57, 38)},
    '402': {'name': 'Mahogany-VY LT', 'rgb': (247, 165, 108)},
    '407': {'name': 'Desert Sand-DK', 'rgb': (187, 134, 78)},
    '413': {'name': 'Pewter Gray-DK', 'rgb': (86, 86, 86)},
    '414': {'name': 'Steel Gray-DK', 'rgb': (140, 140, 140)},
    '415': {'name': 'Pearl Gray', 'rgb': (211, 211, 214)},
    '420': {'name': 'Hazel Nut Brown-DK', 'rgb': (160, 120, 79)},
    '422': {'name': 'Hazel Nut Brown-LT', 'rgb': (198, 159, 123)},
    '433': {'name': 'Brown-MD', 'rgb': (151, 84, 20)},
    '434': {'name': 'Brown-LT', 'rgb': (178, 103, 70)},
    '436': {'name': 'Tan', 'rgb': (203, 144, 81)},
    '437': {'name': 'Tan-LT', 'rgb': (228, 187, 142)},
    '444': {'name': 'Lemon-DK', 'rgb': (255, 198, 0)},
    '445': {'name': 'Lemon-LT', 'rgb': (255, 255, 119)},
    '451': {'name': 'Shell Gray-DK', 'rgb': (145, 123, 115)},
    '452': {'name': 'Shell Gray-MD', 'rgb': (181, 166, 161)},
    '453': {'name': 'Shell Gray-LT', 'rgb': (215, 206, 203)},
    '469': {'name': 'Avocado Green', 'rgb': (114, 132, 71)},
    '470': {'name': 'Avocado Green-LT', 'rgb': (148, 171, 79)},
    '471': {'name': 'Avocado Green-VY LT', 'rgb': (174, 191, 121)},
    '472': {'name': 'Avocado Green-Ultra LT', 'rgb': (214, 231, 173)},
    '498': {'name': 'Christmas Red-DK', 'rgb': (167, 19, 43)},
    '500': {'name': 'Blue Green-VY DK', 'rgb': (0, 67, 55)},
    '501': {'name': 'Blue Green-DK', 'rgb': (61, 99, 81)},
    '502': {'name': 'Blue Green', 'rgb': (134, 158, 134)},
    '503': {'name': 'Blue Green-MD', 'rgb': (164, 189, 164)},
    '504': {'name': 'Blue Green-LT', 'rgb': (194, 216, 194)},
    '517': {'name': 'Wedgwood-DK', 'rgb': (59, 118, 143)},
    '518': {'name': 'Wedgwood-LT', 'rgb': (101, 165, 188)},
    '519': {'name': 'Sky Blue', 'rgb': (135, 195, 215)},
    '520': {'name': 'Fern Green-DK', 'rgb': (78, 95, 75)},
    '522': {'name': 'Fern Green', 'rgb': (154, 174, 151)},
    '523': {'name': 'Fern Green-LT', 'rgb': (168, 189, 165)},
    '524': {'name': 'Fern Green-VY LT', 'rgb': (204, 220, 201)},
    '535': {'name': 'Ash Gray-VY LT', 'rgb': (99, 99, 99)},
    '543': {'name': 'Beige Brown-Ultra VY LT', 'rgb': (242, 227, 206)},
    '550': {'name': 'Violet-VY DK', 'rgb': (92, 24, 125)},
    '552': {'name': 'Violet-MD', 'rgb': (153, 102, 169)},
    '553': {'name': 'Violet', 'rgb': (161, 125, 171)},
    '554': {'name': 'Violet-LT', 'rgb': (219, 180, 219)},
    '561': {'name': 'Celadon Green-VY DK', 'rgb': (64, 95, 73)},
    '562': {'name': 'Jade-MD', 'rgb': (83, 130, 98)},
    '563': {'name': 'Jade-LT', 'rgb': (158, 190, 173)},
    '564': {'name': 'Jade-VY LT', 'rgb': (183, 208, 190)},
    '580': {'name': 'Moss Green-DK', 'rgb': (0, 103, 0)},
    '598': {'name': 'Turquoise-LT', 'rgb': (209, 230, 225)},
    '600': {'name': 'Cranberry-VY DK', 'rgb': (207, 65, 129)},
    '601': {'name': 'Cranberry-DK', 'rgb': (214, 79, 135)},
    '602': {'name': 'Cranberry-MD', 'rgb': (227, 109, 155)},
    '603': {'name': 'Cranberry', 'rgb': (255, 164, 190)},
    '604': {'name': 'Cranberry-LT', 'rgb': (255, 189, 202)},
    '605': {'name': 'Cranberry-VY LT', 'rgb': (255, 207, 214)},
    '606': {'name': 'Bright Orange-Red', 'rgb': (255, 0, 0)},
    '608': {'name': 'Bright Orange', 'rgb': (255, 91, 0)},
    '610': {'name': 'Drab Brown-VY DK', 'rgb': (101, 83, 51)},
    '611': {'name': 'Drab Brown-DK', 'rgb': (149, 111, 81)},
    '612': {'name': 'Drab Brown-MD', 'rgb': (188, 140, 111)},
    '613': {'name': 'Drab Brown-LT', 'rgb': (220, 176, 146)},
    '632': {'name': 'Desert Sand-Ultra VY DK', 'rgb': (134, 80, 51)},
    '640': {'name': 'Beige Gray-VY DK', 'rgb': (148, 132, 119)},
    '642': {'name': 'Beige Gray-DK', 'rgb': (164, 148, 133)},
    '644': {'name': 'Beige Gray-MD', 'rgb': (221, 203, 188)},
    '645': {'name': 'Beaver Gray-VY DK', 'rgb': (111, 111, 111)},
    '646': {'name': 'Beaver Gray-DK', 'rgb': (135, 135, 135)},
    '647': {'name': 'Beaver Gray-MD', 'rgb': (176, 176, 176)},
    '648': {'name': 'Beaver Gray-LT', 'rgb': (229, 229, 229)},
    '666': {'name': 'Christmas Red-LT', 'rgb': (213, 39, 86)},
    '676': {'name': 'Old Gold-LT', 'rgb': (229, 198, 109)},
    '677': {'name': 'Old Gold-VY LT', 'rgb': (243, 228, 171)},
    '680': {'name': 'Old Gold-DK', 'rgb': (188, 140, 14)},
    '699': {'name': 'Christmas Green', 'rgb': (0, 96, 47)},
    '700': {'name': 'Christmas Green-BRT', 'rgb': (0, 123, 58)},
    '701': {'name': 'Christmas Green-LT', 'rgb': (67, 140, 90)},
    '702': {'name': 'Kelly Green', 'rgb': (79, 158, 66)},
    '703': {'name': 'Chartreuse', 'rgb': (124, 181, 67)},
    '704': {'name': 'Chartreuse-BRT', 'rgb': (156, 203, 84)},
    '712': {'name': 'Cream', 'rgb': (255, 251, 239)},
    '718': {'name': 'Plum', 'rgb': (204, 78, 156)},
    '720': {'name': 'Orange Spice-DK', 'rgb': (229, 91, 0)},
    '721': {'name': 'Orange Spice-MD', 'rgb': (242, 125, 16)},
    '722': {'name': 'Orange Spice-LT', 'rgb': (242, 151, 79)},
    '725': {'name': 'Topaz', 'rgb': (255, 200, 124)},
    '726': {'name': 'Topaz-LT', 'rgb': (255, 223, 113)},
    '727': {'name': 'Topaz-VY LT', 'rgb': (255, 241, 175)},
    '729': {'name': 'Old Gold-MD', 'rgb': (208, 142, 21)},
    '730': {'name': 'Olive Green-VY DK', 'rgb': (133, 114, 99)},
    '731': {'name': 'Olive Green-DK', 'rgb': (154, 131, 108)},
    '732': {'name': 'Olive Green', 'rgb': (154, 131, 108)},
    '733': {'name': 'Olive Green-MD', 'rgb': (189, 166, 132)},
    '734': {'name': 'Olive Green-LT', 'rgb': (189, 166, 132)},
    '738': {'name': 'Tan-VY LT', 'rgb': (236, 204, 158)},
    '739': {'name': 'Tan-Ultra VY LT', 'rgb': (248, 220, 193)},
    '740': {'name': 'Tangerine', 'rgb': (255, 131, 19)},
    '741': {'name': 'Tangerine-MD', 'rgb': (255, 163, 43)},
    '742': {'name': 'Tangerine-LT', 'rgb': (255, 191, 87)},
    '743': {'name': 'Yellow-MD', 'rgb': (254, 211, 118)},
    '744': {'name': 'Yellow-PALE', 'rgb': (255, 239, 170)},
    '745': {'name': 'Yellow-LT PALE', 'rgb': (255, 235, 132)},
    '746': {'name': 'Off White', 'rgb': (252, 252, 245)},
    '747': {'name': 'Sky Blue-VY LT', 'rgb': (232, 255, 255)},
    '754': {'name': 'Peach-LT', 'rgb': (250, 208, 196)},
    '758': {'name': 'Terra Cotta-VY LT', 'rgb': (250, 192, 176)},
    '760': {'name': 'Salmon', 'rgb': (245, 131, 131)},
    '761': {'name': 'Salmon-LT', 'rgb': (255, 173, 164)},
    '762': {'name': 'Pearl Grey - VY LT', 'rgb': (232, 232, 229)},
    '772': {'name': 'Pine Green-VY LT', 'rgb': (213, 229, 187)},
    '775': {'name': 'Baby Blue-VY LT', 'rgb': (220, 234, 255)},
    '776': {'name': 'Pink-MD', 'rgb': (255, 174, 174)},
    '777': {'name': 'Raspberry-VY DK', 'rgb': (146, 85, 130)},
    '778': {'name': 'Antique Mauve-VY LT', 'rgb': (223, 196, 202)},
    '780': {'name': 'Topaz-Ultra VY DK', 'rgb': (153, 100, 43)},
    '781': {'name': 'Topaz-VY DK', 'rgb': (165, 110, 48)},
    '782': {'name': 'Topaz-DK', 'rgb': (181, 124, 45)},
    '783': {'name': 'Topaz-MD', 'rgb': (204, 142, 73)},
    '791': {'name': 'Cornflower Blue-VY DK', 'rgb': (68, 85, 102)},
    '792': {'name': 'Cornflower Blue-DK', 'rgb': (103, 127, 153)},
    '793': {'name': 'Cornflower Blue-MD', 'rgb': (123, 151, 176)},
    '794': {'name': 'Cornflower Blue-LT', 'rgb': (135, 176, 206)},
    '796': {'name': 'Royal Blue-DK', 'rgb': (30, 58, 95)},
    '800': {'name': 'Delft-PALE', 'rgb': (183, 214, 230)},
    '801': {'name': 'Coffee Brown-DK', 'rgb': (101, 75, 47)},
    '806': {'name': 'Peacock Blue-DK', 'rgb': (58, 147, 165)},
    '807': {'name': 'Peacock Blue', 'rgb': (102, 167, 178)},
    '809': {'name': 'Delft', 'rgb': (148, 190, 216)},
    '813': {'name': 'Blue-LT', 'rgb': (178, 200, 216)},
    '814': {'name': 'Garnet-DK', 'rgb': (162, 0, 88)},
    '815': {'name': 'Garnet-MD', 'rgb': (162, 0, 88)},
    '816': {'name': 'Garnet', 'rgb': (162, 0, 88)},
    '817': {'name': 'Coral Red-VY DK', 'rgb': (189, 59, 68)},
    '818': {'name': 'Baby Pink', 'rgb': (255, 222, 230)},
    '819': {'name': 'Baby Pink-LT', 'rgb': (255, 238, 240)},
    '820': {'name': 'Royal Blue-VY DK', 'rgb': (20, 37, 79)},
    '822': {'name': 'Beige Gray-LT', 'rgb': (231, 213, 198)},
    '823': {'name': 'Navy Blue-DK', 'rgb': (0, 46, 86)},
    '824': {'name': 'Blue-VY DK', 'rgb': (53, 90, 131)},
    '825': {'name': 'Blue-DK', 'rgb': (83, 130, 161)},
    '826': {'name': 'Blue-MD', 'rgb': (123, 151, 176)},
    '827': {'name': 'Blue-VY LT', 'rgb': (187, 208, 218)},
    '828': {'name': 'Blue-Ultra VY LT', 'rgb': (237, 247, 238)},
    '829': {'name': 'Golden Olive-VY DK', 'rgb': (133, 99, 99)},
    '830': {'name': 'Golden Olive-DK', 'rgb': (154, 131, 108)},
    '831': {'name': 'Golden Olive-MD', 'rgb': (189, 166, 132)},
    '832': {'name': 'Golden Olive', 'rgb': (204, 183, 132)},
    '833': {'name': 'Golden Olive-LT', 'rgb': (219, 198, 147)},
    '834': {'name': 'Golden Olive-VY LT', 'rgb': (234, 213, 162)},
    '838': {'name': 'Beige Brown-VY DK', 'rgb': (94, 70, 56)},
    '839': {'name': 'Beige Brown-DK', 'rgb': (113, 85, 71)},
    '840': {'name': 'Beige Brown-MD', 'rgb': (152, 119, 102)},
    '841': {'name': 'Beige Brown-LT', 'rgb': (186, 146, 127)},
    '842': {'name': 'Beige Brown-VY LT', 'rgb': (209, 166, 147)},
    '844': {'name': 'Beaver Gray-Ultra DK', 'rgb': (72, 72, 72)},
    '869': {'name': 'Hazel Nut Brown-VY DK', 'rgb': (131, 94, 55)},
    '890': {'name': 'Pistachio Green-Ultra DK', 'rgb': (23, 81, 39)},
    '891': {'name': 'Carnation-DK', 'rgb': (255, 104, 107)},
    '892': {'name': 'Carnation-MD', 'rgb': (255, 131, 134)},
    '893': {'name': 'Carnation-LT', 'rgb': (255, 183, 185)},
    '894': {'name': 'Carnation-VY LT', 'rgb': (255, 206, 207)},
    '895': {'name': 'Hunter Green-VY DK', 'rgb': (89, 102, 66)},
    '898': {'name': 'Coffee Brown-VY DK', 'rgb': (73, 54, 32)},
    '899': {'name': 'Rose-MD', 'rgb': (233, 138, 155)},
    '900': {'name': 'Burnt Orange-DK', 'rgb': (209, 69, 0)},
    '902': {'name': 'Garnet-VY DK', 'rgb': (133, 17, 76)},
    '904': {'name': 'Parrot Green-VY DK', 'rgb': (99, 119, 66)},
    '905': {'name': 'Parrot Green-DK', 'rgb': (119, 144, 73)},
    '906': {'name': 'Parrot Green-MD', 'rgb': (148, 171, 79)},
    '907': {'name': 'Parrot Green-LT', 'rgb': (174, 191, 121)},
    '909': {'name': 'Emerald Green-VY DK', 'rgb': (18, 119, 89)},
    '910': {'name': 'Emerald Green-DK', 'rgb': (18, 119, 89)},
    '911': {'name': 'Emerald Green-MD', 'rgb': (18, 119, 89)},
    '912': {'name': 'Emerald Green-LT', 'rgb': (18, 136, 98)},
    '913': {'name': 'Nile Green-MD', 'rgb': (146, 203, 160)},
    '915': {'name': 'Plum-DK', 'rgb': (163, 42, 113)},
    '917': {'name': 'Plum-MD', 'rgb': (183, 67, 130)},
    '918': {'name': 'Red Copper-DK', 'rgb': (131, 43, 45)},
    '919': {'name': 'Red Copper', 'rgb': (181, 67, 59)},
    '920': {'name': 'Copper-MD', 'rgb': (204, 102, 73)},
    '921': {'name': 'Copper', 'rgb': (204, 102, 73)},
    '922': {'name': 'Copper-LT', 'rgb': (227, 134, 91)},
    '924': {'name': 'Gray Green-VY DK', 'rgb': (77, 102, 93)},
    '926': {'name': 'Gray Green-MD', 'rgb': (108, 130, 125)},
    '927': {'name': 'Gray Green-LT', 'rgb': (158, 177, 172)},
    '928': {'name': 'Gray Green-VY LT', 'rgb': (207, 218, 215)},
    '930': {'name': 'Antique Blue-DK', 'rgb': (83, 105, 124)},
    '931': {'name': 'Antique Blue-MD', 'rgb': (115, 134, 158)},
    '932': {'name': 'Antique Blue-LT', 'rgb': (158, 176, 191)},
    '934': {'name': 'Black Avocado Green', 'rgb': (56, 79, 38)},
    '935': {'name': 'Avocado Green-DK', 'rgb': (84, 95, 51)},
    '936': {'name': 'Avocado Green-VY DK', 'rgb': (81, 92, 49)},
    '937': {'name': 'Avocado Green-MD', 'rgb': (97, 122, 82)},
    '938': {'name': 'Coffee Brown-Ultra DK', 'rgb': (54, 31, 22)},
    '939': {'name': 'Navy Blue-VY DK', 'rgb': (0, 32, 74)},
    '943': {'name': 'Aquamarine-MD', 'rgb': (0, 178, 149)},
    '945': {'name': 'Peach Beige', 'rgb': (250, 218, 194)},
    '946': {'name': 'Burnt Orange-MD', 'rgb': (242, 125, 16)},
    '947': {'name': 'Burnt Orange', 'rgb': (255, 123, 77)},
    '948': {'name': 'Peach-VY LT', 'rgb': (255, 243, 231)},
    '950': {'name': 'Desert Sand-LT', 'rgb': (237, 186, 140)},
    '951': {'name': 'Tawny-LT', 'rgb': (253, 211, 176)},
    '954': {'name': 'Nile Green', 'rgb': (172, 225, 175)},
    '955': {'name': 'Nile Green-LT', 'rgb': (172, 225, 175)},
    '956': {'name': 'Geranium', 'rgb': (255, 109, 115)},
    '957': {'name': 'Geranium-PALE', 'rgb': (255, 204, 208)},
    '958': {'name': 'Seagreen-DK', 'rgb': (0, 160, 130)},
    '959': {'name': 'Seagreen-MD', 'rgb': (172, 225, 175)},
    '961': {'name': 'Dusty Rose-DK', 'rgb': (207, 65, 129)},
    '962': {'name': 'Dusty Rose-MD', 'rgb': (240, 146, 164)},
    '963': {'name': 'Dusty Rose-Ultra VY LT', 'rgb': (255, 227, 230)},
    '964': {'name': 'Seagreen-LT', 'rgb': (208, 236, 211)},
    '966': {'name': 'Baby Green-MD', 'rgb': (183, 208, 190)},
    '967': {'name': 'Apricot-VY LT', 'rgb': (255, 230, 211)},
    '970': {'name': 'Pumpkin-LT', 'rgb': (247, 139, 19)},
    '971': {'name': 'Pumpkin', 'rgb': (247, 139, 19)},
    '972': {'name': 'Canary-DP', 'rgb': (255, 146, 0)},
    '973': {'name': 'Canary-BRT', 'rgb': (255, 227, 0)},
    '975': {'name': 'Golden Brown-DK', 'rgb': (181, 92, 37)},
    '976': {'name': 'Golden Brown-MD', 'rgb': (246, 141, 57)},
    '977': {'name': 'Golden Brown-LT', 'rgb': (255, 181, 103)},
    '986': {'name': 'Forest Green-VY DK', 'rgb': (86, 119, 86)},
    '987': {'name': 'Forest Green-DK', 'rgb': (86, 119, 86)},
    '988': {'name': 'Forest Green-MD', 'rgb': (134, 158, 134)},
    '989': {'name': 'Forest Green', 'rgb': (134, 158, 134)},
    '991': {'name': 'Aquamarine-DK', 'rgb': (19, 133, 119)},
    '992': {'name': 'Aquamarine', 'rgb': (128, 191, 177)},
    '993': {'name': 'Aquamarine-LT', 'rgb': (192, 224, 200)},
    '995': {'name': 'Electric Blue-DK', 'rgb': (0, 123, 167)},
    '996': {'name': 'Electric Blue-MD', 'rgb': (135, 195, 215)},
    '3011': {'name': 'Khaki Green-DK', 'rgb': (120, 118, 80)},
    '3012': {'name': 'Khaki Green-MD', 'rgb': (164, 161, 123)},
    '3013': {'name': 'Khaki Green-LT', 'rgb': (204, 201, 164)},
    '3021': {'name': 'Brown Gray-VY DK', 'rgb': (81, 79, 79)},
    '3022': {'name': 'Brown Gray-MD', 'rgb': (142, 140, 140)},
    '3023': {'name': 'Brown Gray-LT', 'rgb': (181, 176, 173)},
    '3024': {'name': 'Brown Gray-VY LT', 'rgb': (234, 231, 230)},
    '3031': {'name': 'Mocha Brown-VY DK', 'rgb': (79, 67, 47)},
    '3032': {'name': 'Mocha Brown-MD', 'rgb': (178, 166, 146)},
    '3033': {'name': 'Mocha Brown-VY LT', 'rgb': (227, 218, 201)},
    '3041': {'name': 'Antique Violet-MD', 'rgb': (134, 119, 155)},
    '3042': {'name': 'Antique Violet-LT', 'rgb': (183, 169, 189)},
    '3045': {'name': 'Yellow Beige-DK', 'rgb': (218, 165, 32)},
    '3046': {'name': 'Yellow Beige-MD', 'rgb': (229, 198, 109)},
    '3047': {'name': 'Yellow Beige-LT', 'rgb': (255, 228, 181)},
    '3051': {'name': 'Green Gray-DK', 'rgb': (95, 95, 95)},
    '3052': {'name': 'Green Gray-MD', 'rgb': (157, 157, 142)},
    '3053': {'name': 'Green Gray', 'rgb': (204, 204, 176)},
    '3064': {'name': 'Desert Sand', 'rgb': (192, 119, 83)},
    '3072': {'name': 'Beaver Gray-VY LT', 'rgb': (230, 230, 230)},
    '3078': {'name': 'Golden Yellow-VY LT', 'rgb': (253, 249, 205)},
    '3325': {'name': 'Baby Blue-LT', 'rgb': (179, 209, 252)},
    '3326': {'name': 'Rose-LT', 'rgb': (255, 157, 174)},
    '3328': {'name': 'Salmon-DK', 'rgb': (188, 64, 119)},
    '3340': {'name': 'Apricot-MD', 'rgb': (255, 123, 77)},
    '3341': {'name': 'Apricot', 'rgb': (255, 172, 162)},
    '3345': {'name': 'Hunter Green-DK', 'rgb': (89, 102, 66)},
    '3346': {'name': 'Hunter Green', 'rgb': (89, 119, 86)},
    '3347': {'name': 'Yellow Green-MD', 'rgb': (134, 158, 134)},
    '3348': {'name': 'Yellow Green-LT', 'rgb': (213, 229, 187)},
    '3350': {'name': 'Dusty Rose-Ultra DK', 'rgb': (183, 67, 130)},
    '3354': {'name': 'Dusty Rose-LT', 'rgb': (255, 187, 187)},
    '3362': {'name': 'Pine Green-DK', 'rgb': (95, 119, 95)},
    '3363': {'name': 'Pine Green-MD', 'rgb': (134, 158, 134)},
    '3364': {'name': 'Pine Green', 'rgb': (152, 174, 151)},
    '3371': {'name': 'Black Brown', 'rgb': (27, 18, 14)},
    '3607': {'name': 'Plum-LT', 'rgb': (199, 123, 156)},
    '3608': {'name': 'Plum-VY LT', 'rgb': (221, 154, 180)},
    '3609': {'name': 'Plum-Ultra LT', 'rgb': (255, 206, 227)},
    '3685': {'name': 'Mauve-DK', 'rgb': (162, 80, 123)},
    '3687': {'name': 'Mauve', 'rgb': (199, 123, 156)},
    '3688': {'name': 'Mauve-MD', 'rgb': (255, 187, 187)},
    '3689': {'name': 'Mauve-LT', 'rgb': (255, 206, 207)},
    '3705': {'name': 'Melon-DK', 'rgb': (255, 51, 119)},
    '3706': {'name': 'Melon-MD', 'rgb': (255, 123, 156)},
    '3708': {'name': 'Melon-LT', 'rgb': (254, 223, 228)},
    '3712': {'name': 'Salmon-MD', 'rgb': (242, 125, 125)},
    '3713': {'name': 'Salmon-VY LT', 'rgb': (255, 206, 207)},
    '3716': {'name': 'Dusty Rose-VY LT', 'rgb': (255, 193, 194)},
    '3721': {'name': 'Shell Pink-DK', 'rgb': (167, 84, 109)},
    '3722': {'name': 'Shell Pink', 'rgb': (199, 123, 139)},
    '3726': {'name': 'Antique Mauve-DK', 'rgb': (177, 101, 130)},
    '3727': {'name': 'Antique Mauve-LT', 'rgb': (255, 193, 204)},
    '3731': {'name': 'Dusty Rose-VY DK', 'rgb': (219, 101, 139)},
    '3733': {'name': 'Dusty Rose', 'rgb': (255, 154, 174)},
    '3740': {'name': 'Antique Violet-DK', 'rgb': (99, 24, 136)},
    '3743': {'name': 'Antique Violet-VY LT', 'rgb': (215, 206, 203)},
    '3746': {'name': 'Blue Violet-DK', 'rgb': (153, 102, 169)},
    '3747': {'name': 'Blue Violet-VY LT', 'rgb': (230, 234, 244)},
    '3750': {'name': 'Antique Blue-VY DK', 'rgb': (61, 84, 115)},
    '3752': {'name': 'Antique Blue-VY LT', 'rgb': (199, 210, 220)},
    '3753': {'name': 'Antique Blue-Ultra VY LT', 'rgb': (237, 247, 238)},
    '3755': {'name': 'Baby Blue', 'rgb': (121, 178, 220)},
    '3756': {'name': 'Baby Blue-Ultra VY LT', 'rgb': (252, 252, 252)},
    '3760': {'name': 'Wedgwood-MD', 'rgb': (101, 165, 188)},
    '3761': {'name': 'Sky Blue-LT', 'rgb': (232, 255, 255)},
    '3765': {'name': 'Peacock Blue-VY DK', 'rgb': (58, 110, 165)},
    '3766': {'name': 'Peacock Blue-LT', 'rgb': (58, 147, 165)},
    '3768': {'name': 'Gray Green-DK', 'rgb': (95, 119, 95)},
    '3770': {'name': 'Tawny-VY LT', 'rgb': (255, 238, 227)},
    '3771': {'name': 'Terra Cotta-Ultra VY LT', 'rgb': (244, 187, 169)},
    '3772': {'name': 'Desert Sand-VY DK', 'rgb': (156, 125, 82)},
    '3773': {'name': 'Desert Sand-MD', 'rgb': (196, 155, 108)},
    '3774': {'name': 'Desert Sand-VY LT', 'rgb': (237, 204, 171)},
    '3776': {'name': 'Mahogany-LT', 'rgb': (209, 102, 84)},
    '3777': {'name': 'Terra Cotta-VY DK', 'rgb': (134, 48, 34)},
    '3778': {'name': 'Terra Cotta', 'rgb': (237, 134, 115)},
    '3779': {'name': 'Terra Cotta-Ultra VY LT', 'rgb': (244, 187, 169)},
    '3781': {'name': 'Mocha Brown-DK', 'rgb': (107, 83, 63)},
    '3782': {'name': 'Mocha Brown-LT', 'rgb': (210, 188, 166)},
    '3787': {'name': 'Brown Gray-DK', 'rgb': (111, 111, 111)},
    '3790': {'name': 'Beige Gray-Ultra DK', 'rgb': (125, 115, 107)},
    '3799': {'name': 'Pewter Gray-VY DK', 'rgb': (71, 71, 71)},
    '3801': {'name': 'Christmas Red-VY DK', 'rgb': (231, 18, 97)},
    '3802': {'name': 'Antique Mauve-VY DK', 'rgb': (112, 71, 102)},
    '3803': {'name': 'Mauve-DK', 'rgb': (170, 61, 123)},
    '3804': {'name': 'Cyclamen Pink-DK', 'rgb': (224, 48, 113)},
    '3805': {'name': 'Cyclamen Pink', 'rgb': (255, 51, 119)},
    '3806': {'name': 'Cyclamen Pink-LT', 'rgb': (255, 123, 156)},
    '3807': {'name': 'Cornflower Blue', 'rgb': (103, 127, 153)},
    '3808': {'name': 'Turquoise-Ultra VY DK', 'rgb': (54, 105, 112)},
    '3809': {'name': 'Turquoise-VY DK', 'rgb': (54, 105, 112)},
    '3810': {'name': 'Turquoise-DK', 'rgb': (72, 142, 154)},
    '3811': {'name': 'Turquoise-VY LT', 'rgb': (187, 222, 222)},
    '3812': {'name': 'Seagreen-VY DK', 'rgb': (47, 140, 132)},
    '3813': {'name': 'Blue Green-LT', 'rgb': (178, 212, 189)},
    '3814': {'name': 'Aquamarine', 'rgb': (80, 139, 125)},
    '3815': {'name': 'Celadon Green-DK', 'rgb': (71, 118, 101)},
    '3816': {'name': 'Celadon Green', 'rgb': (109, 145, 115)},
    '3817': {'name': 'Celadon Green-LT', 'rgb': (158, 190, 173)},
    '3818': {'name': 'Emerald Green-Ultra VY DK', 'rgb': (17, 86, 78)},
    '3819': {'name': 'Moss Green-LT', 'rgb': (224, 232, 104)},
    '3820': {'name': 'Straw-DK', 'rgb': (223, 182, 95)},
    '3821': {'name': 'Straw', 'rgb': (243, 206, 117)},
    '3822': {'name': 'Straw-LT', 'rgb': (246, 220, 152)},
    '3823': {'name': 'Yellow-Ultra PALE', 'rgb': (255, 253, 227)},
    '3824': {'name': 'Apricot-LT', 'rgb': (254, 205, 194)},
    '3825': {'name': 'Pumpkin-PALE', 'rgb': (253, 189, 150)},
    '3826': {'name': 'Golden Brown', 'rgb': (173, 114, 57)},
    '3827': {'name': 'Golden Brown-PALE', 'rgb': (247, 187, 119)},
    '3828': {'name': 'Hazel Nut Brown', 'rgb': (183, 139, 97)},
    '3829': {'name': 'Old Gold-VY DK', 'rgb': (169, 130, 4)},
    '3830': {'name': 'Terra Cotta', 'rgb': (185, 85, 68)},
    '3831': {'name': 'Raspberry-DK', 'rgb': (179, 47, 72)},
    '3832': {'name': 'Raspberry-MD', 'rgb': (219, 101, 139)},
    '3833': {'name': 'Raspberry-LT', 'rgb': (234, 134, 162)},
    '3834': {'name': 'Grape-DK', 'rgb': (114, 27, 96)},
    '3835': {'name': 'Grape-MD', 'rgb': (148, 91, 128)},
    '3836': {'name': 'Grape-LT', 'rgb': (186, 145, 170)},
    '3837': {'name': 'Lavender-Ultra DK', 'rgb': (133, 99, 133)},
    '3838': {'name': 'Lavender Blue-DK', 'rgb': (89, 111, 142)},
    '3839': {'name': 'Lavender Blue-MD', 'rgb': (123, 142, 171)},
    '3840': {'name': 'Lavender Blue-LT', 'rgb': (176, 192, 218)},
    '3841': {'name': 'Baby Blue-PALE', 'rgb': (205, 223, 237)},
    '3842': {'name': 'Wedgwood-DK', 'rgb': (51, 102, 119)},
    '3843': {'name': 'Electric Blue', 'rgb': (20, 170, 208)},
    '3844': {'name': 'Bright Turquoise-DK', 'rgb': (20, 170, 208)},
    '3845': {'name': 'Bright Turquoise-MD', 'rgb': (4, 196, 202)},
    '3846': {'name': 'Bright Turquoise-LT', 'rgb': (6, 227, 230)},
    '3847': {'name': 'Teal Green-DK', 'rgb': (52, 125, 117)},
    '3848': {'name': 'Teal Green-MD', 'rgb': (85, 147, 146)},
    '3849': {'name': 'Teal Green-LT', 'rgb': (82, 171, 165)},
    '3850': {'name': 'Bright Green-DK', 'rgb': (55, 134, 96)},
    '3851': {'name': 'Bright Green-LT', 'rgb': (73, 179, 123)},
    '3852': {'name': 'Straw-VY DK', 'rgb': (205, 157, 55)},
    '3853': {'name': 'Autumn Gold-DK', 'rgb': (242, 140, 52)},
    '3854': {'name': 'Autumn Gold-MD', 'rgb': (242, 175, 109)},
    '3855': {'name': 'Autumn Gold-LT', 'rgb': (250, 211, 150)},
    '3856': {'name': 'Mahogany-Ultra VY LT', 'rgb': (255, 206, 164)},
    '3857': {'name': 'Rosewood-DK', 'rgb': (104, 45, 45)},
    '3858': {'name': 'Rosewood-MD', 'rgb': (149, 85, 85)},
    '3859': {'name': 'Rosewood-LT', 'rgb': (186, 139, 139)},
    '3860': {'name': 'Cocoa', 'rgb': (125, 93, 87)},
    '3861': {'name': 'Cocoa-LT', 'rgb': (166, 136, 129)},
    '3862': {'name': 'Mocha Beige-DK', 'rgb': (138, 110, 86)},
    '3863': {'name': 'Mocha Beige-MD', 'rgb': (164, 131, 105)},
    '3864': {'name': 'Mocha Beige-LT', 'rgb': (203, 182, 156)},
    '3865': {'name': 'Winter White', 'rgb': (249, 249, 249)},
    '3866': {'name': 'Mocha Brown-Ultra VY LT', 'rgb': (250, 240, 227)},
}


class MinimalCrossStitchConverter:
    def __init__(self, max_colors=30, max_size=100):
        self.max_colors = max_colors
        self.max_size = max_size
        self.dmc_colors = []
        for code, data in DMC_PALETTE.items():
            self.dmc_colors.append((code, data['rgb']))

    def load_image(self, image_path):
        try:
            image = Image.open(image_path)
            if image.mode != 'RGB':
                image = image.convert('RGB')
            return image
        except Exception as e:
            print(f"Ошибка загрузки изображения: {e}")
            return None

    def resize_image(self, image):
        width, height = image.size

        if max(width, height) > self.max_size:
            if height > width:
                new_height = self.max_size
                new_width = int(width * self.max_size / height)
            else:
                new_width = self.max_size
                new_height = int(height * self.max_size / width)

            image = image.resize((new_width, new_height), Image.LANCZOS)

        return image

    def color_distance(self, color1, color2):
        red_diff = color1[0] - color2[0]
        green_diff = color1[1] - color2[1]
        blue_diff = color1[2] - color2[2]

        red_squared = red_diff ** 2
        green_squared = green_diff ** 2
        blue_squared = blue_diff ** 2

        sum_of_squares = red_squared + green_squared + blue_squared

        return math.sqrt(sum_of_squares)

    def quantize_colors(self, image):
        pixels = list(image.getdata())

        print("Сопоставление пикселей с DMC цветами...")
        dmc_pixel_mapping = {}
        for pixel in pixels:
            closest_dmc_code, closest_dmc_rgb = self.find_closest_dmc(pixel)
            dmc_pixel_mapping[pixel] = closest_dmc_rgb

        dmc_color_counts = {}
        for dmc_color in dmc_pixel_mapping.values():
            dmc_color_counts[dmc_color] = dmc_color_counts.get(
                dmc_color, 0) + 1

        top_colors = sorted(dmc_color_counts.items(),
                            key=lambda x: x[1], reverse=True)[:self.max_colors]
        selected_colors = [color for color, _ in top_colors]

        return selected_colors

    def find_closest_dmc(self, rgb_color):
        min_distance = float('inf')
        closest_dmc = None

        for dmc_code, dmc_rgb in self.dmc_colors:
            distance = self.color_distance(rgb_color, dmc_rgb)
            if distance < min_distance:
                min_distance = distance
                closest_dmc = (dmc_code, dmc_rgb)

        return closest_dmc

    def create_color_mapping(self, colors):
        mapping = {}

        for i, dmc_color in enumerate(colors):
            dmc_code = None
            for code, data in DMC_PALETTE.items():
                if data['rgb'] == dmc_color:
                    dmc_code = code
                    break

            if dmc_code:
                number = str(i + 1)
                mapping[dmc_color] = {
                    'dmc_code': dmc_code,
                    'dmc_rgb': dmc_color,
                    'dmc_name': DMC_PALETTE[dmc_code]['name'],
                    'number': number
                }

        return mapping

    def find_closest_color(self, pixel, color_palette):
        min_distance = float('inf')
        closest_color = None

        for color in color_palette:
            distance = self.color_distance(pixel, color)
            if distance < min_distance:
                min_distance = distance
                closest_color = color

        return closest_color

    def create_pattern_image(self, image, color_mapping):
        width, height = image.size
        pixels = list(image.getdata())

        dmc_pixels = []
        for pixel in pixels:
            closest_color = self.find_closest_color(
                pixel, list(color_mapping.keys()))
            dmc_pixels.append(closest_color)

        cell_size = 30
        pattern_w = width * cell_size
        pattern_h = height * cell_size
        legend_w = 400
        preview_h = 200

        total_w = pattern_w + legend_w
        total_h = max(pattern_h, preview_h + 300) + 100
        pattern_image = Image.new('RGB', (total_w, total_h), 'white')
        draw = ImageDraw.Draw(pattern_image)

        for i in range(height):
            for j in range(width):
                pixel_idx = i * width + j
                dmc_color = dmc_pixels[pixel_idx]

                if dmc_color in color_mapping:
                    data = color_mapping[dmc_color]
                    dmc_rgb = data['dmc_rgb']
                    number = data['number']

                    x1, y1 = j * cell_size, i * cell_size
                    x2, y2 = x1 + cell_size, y1 + cell_size

                    draw.rectangle([x1, y1, x2, y2],
                                   fill=dmc_rgb, outline='gray')

                    brightness = sum(dmc_rgb) / 3
                    text_color = 'white' if brightness < 127 else 'black'

                    text_x = x1 + cell_size // 2 - 6
                    text_y = y1 + cell_size // 2 - 8
                    draw.text((text_x, text_y), number, fill=text_color)

        for i in range(0, height + 1, 5):
            y = i * cell_size
            draw.line([(0, y), (pattern_w, y)], fill='red', width=1)

        for j in range(0, width + 1, 5):
            x = j * cell_size
            draw.line([(x, 0), (x, pattern_h)], fill='red', width=1)

        for i in range(0, height + 1, 10):
            y = i * cell_size
            draw.line([(0, y), (pattern_w, y)], fill='red', width=3)

        for j in range(0, width + 1, 10):
            x = j * cell_size
            draw.line([(x, 0), (x, pattern_h)], fill='red', width=3)

        preview_x = pattern_w + 20
        preview_y = 20

        preview_image = image.copy()
        preview_image.thumbnail((legend_w - 40, preview_h), Image.LANCZOS)

        draw.text((preview_x, preview_y), "THE ORIGINAL IMAGE:", fill='black')
        preview_y += 30

        pattern_image.paste(preview_image, (preview_x, preview_y))

        legend_y = preview_y + preview_image.size[1] + 40

        draw.text((preview_x, legend_y), "LEGEND:", fill='black')
        legend_y += 40

        for color, data in color_mapping.items():
            legend_color = data['dmc_rgb']

            draw.rectangle([preview_x, legend_y, preview_x + 20, legend_y + 20],
                           fill=legend_color, outline='black')

            brightness = sum(legend_color) / 3
            number_color = 'white' if brightness < 127 else 'black'
            draw.text((preview_x + 6, legend_y + 4), data['number'],
                      fill=number_color)

            legend_text = f"DMC {data['dmc_code']} - {data['dmc_name']}"
            draw.text((preview_x + 30, legend_y + 5),
                      legend_text, fill='black')

            legend_y += 30

        info_y = pattern_h + 20
        draw.text((20, info_y), f"Size: {width} x {height}", fill='black')
        draw.text((20, info_y + 20),
                  f"Colors: {len(color_mapping)}", fill='black')

        return pattern_image

    def convert_to_pattern(self, image_path, output_filename):
        print("* Загрузка изображения...")
        image = self.load_image(image_path)

        if not image:
            return None

        print(
            f"    - Исходный размер: {image.size[0]}×{image.size[1]} пикселей")

        print("* Изменение размера...")
        image = self.resize_image(image)
        print(f"    - Новый размер: {image.size[0]}×{image.size[1]} пикселей")

        print("* Кватизация цветов...")
        colors = self.quantize_colors(image)
        print(f"   - Выбрано цветов: {len(colors)}")

        print("* Сопоставление с палитрой DMC...")
        color_mapping = self.create_color_mapping(colors)

        print("* Создание схемы...")
        pattern_image = self.create_pattern_image(image, color_mapping)

        pattern_image.save(output_filename, 'PNG')
        print(f"* Схема сохранена: {output_filename}")

        print()
        print("СПИСОК DMC:")
        print("=" * 50)
        for color, data in color_mapping.items():
            print(
                f"{data['number']}. DMC {data['dmc_code']} - {data['dmc_name']}")

        return pattern_image, color_mapping

def main():
    converter = MinimalCrossStitchConverter(max_colors=30, max_size=100)

    image_path = input("Путь к изображению: ")
    max_colors = int(input("Максимальное количество цветов: ") or "30")
    max_size = int(input("Максимальный размер стороны: ") or "100")

    converter.max_colors = max_colors
    converter.max_size = max_size

    print()
    print("Начало конвертации...")

    result = converter.convert_to_pattern(image_path, "scheme.png")

    if result:
        print()
        print("✓ Схема успешно создана!")
        print("✓ Файл сохранен как 'scheme.png'")
    else:
        print()
        print("✗ Ошибка при создании схемы")


if __name__ == "__main__":
    main()
