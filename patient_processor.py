import pandas as pd


class PatientProcessor:
    patient_folder_path: str
    patient_name: str
    before_images_folder_path: str
    after_images_folder_path: str

    # Points for "eyebrows_raising" exercise (exercise no. 01)
    eyebrows_raising_right_side_points = [107, 66, 105, 63, 70]
    eyebrows_raising_left_side_points = [336, 296, 334, 293, 300]
    exercise_points = {'eyebrows_raising':
                           (eyebrows_raising_right_side_points, eyebrows_raising_left_side_points)}

    # Points for "eyebrows_frowning" exercise (exercise no. 02)
    eyebrows_frowning_right_side_points = [107, 55, 66, 65]
    eyebrows_frowning_left_side_points = [336, 285, 296, 295]
    exercise_points['eyebrows_frowning'] = \
        (eyebrows_frowning_right_side_points, eyebrows_frowning_left_side_points)

    # Points for "eyes_squeezing" exercise (exercise no. 03)
    eyes_squeezing_right_side_points = [173, 157, 158, 159, 160, 161, 246, 155, 154, 153,
                                        145, 144, 163, 7]
    eyes_squeezing_left_side_points = [398, 384, 385, 386, 387, 388, 466, 382, 381, 380,
                                       374, 373, 390, 249]
    exercise_points['eyes_squeezing'] = \
        (eyes_squeezing_right_side_points, eyes_squeezing_left_side_points)

    # Points for "forced_eyes_squeezing" exercise (exercise no. 04)
    forced_eyes_squeezing_right_side_points = [65, 52, 53, 46, 156, 70, 124, 143, 35, 111,
                                               117, 31, 228, 25, 110, 229, 24, 23, 230, 22,
                                               231, 26, 232, 233, 118, 119, 120, 121]
    forced_eyes_squeezing_left_side_points = [295, 282, 283, 276, 383, 300, 353, 372, 265, 340,
                                              346, 261, 448, 255, 339, 449, 254, 253, 450, 252,
                                              451, 256, 452, 453, 347, 348, 349, 350]
    exercise_points['forced_eyes_squeezing'] = \
        (forced_eyes_squeezing_right_side_points, forced_eyes_squeezing_left_side_points)

    # Points for "nose_wrinkling" exercise (exercise no. 05)
    nose_wrinkling_right_side_points = [108, 107, 55, 193, 122, 188, 196, 174, 236, 3,
                                        114, 128, 217, 126, 198, 209, 49]
    nose_wrinkling_left_side_points = [337, 336, 285, 417, 351, 412, 419, 399, 456, 248,
                                       343, 357, 437, 355, 420, 429, 279]
    exercise_points['nose_wrinkling'] = \
        (nose_wrinkling_right_side_points, nose_wrinkling_left_side_points)

    # Points for "lips_struggling" exercise (exercise no. 07)
    lips_struggling_right_side_points = [37, 39, 40, 185, 61, 146, 91, 181, 84]
    lips_struggling_left_side_points = [267, 269, 270, 409, 291, 375, 321, 405, 314]
    exercise_points['lips_struggling'] = \
        (lips_struggling_right_side_points, lips_struggling_left_side_points)

    # Points for "letter_i" exercise (exercise no. 08)
    letter_i_right_side_points = [203, 206, 216, 207, 205, 36, 50, 123, 117, 76,
                                  61, 185, 186, 57]
    letter_i_left_side_points = [423, 426, 436, 427, 425, 266, 280, 352, 346, 306,
                                 291, 409, 410, 287]
    exercise_points['letter_i'] = \
        (letter_i_right_side_points, letter_i_left_side_points)

    # Points for "closed_smile" exercise (exercise no. 09)
    closed_smile_right_side_points = [207, 187, 147, 213, 192]
    closed_smile_left_side_points = [427, 411, 376, 433, 416]
    exercise_points['closed_smile'] = \
        (closed_smile_right_side_points, closed_smile_left_side_points)

    # Points for "mouth_opening" exercise (exercise no. 10)
    mouth_opening_right_side_points = [37, 39, 40, 185, 92, 203, 143, 126, 217, 114,
                                       146, 91, 181, 84, 7, 106, 104, 162, 194, 211,
                                       32, 83, 201]
    mouth_opening_left_side_points = [267, 269, 270, 409, 322, 423, 372, 355, 437, 343,
                                      375, 321, 405, 314, 249, 335, 333, 389, 418, 431,
                                      262, 313, 421]
    exercise_points['mouth_opening'] = \
        (mouth_opening_right_side_points, mouth_opening_left_side_points)

    # Points for "cheeks_puffing" exercise (exercise no. 11)
    cheeks_puffing_right_side_points = [207, 187, 147, 213, 192, 205, 50, 123, 214]
    cheeks_puffing_left_side_points = [427, 411, 376, 433, 416, 425, 280, 352, 434]
    exercise_points['cheeks_puffing'] = \
        (cheeks_puffing_right_side_points, cheeks_puffing_left_side_points)

    # Points for "lower_lip_raising" exercise (exercise no. 12)
    lower_lip_raising_right_side_points = [61, 146, 91, 181, 84, 43, 106, 182, 204, 194,
                                           211, 32, 203, 171, 140, 170, 159, 210]
    lower_lip_raising_left_side_points = [291, 375, 321, 405, 314, 273, 335, 406, 424, 418,
                                          431, 262, 423, 396, 369, 395, 386, 430]
    exercise_points['lower_lip_raising'] = \
        (lower_lip_raising_right_side_points, lower_lip_raising_left_side_points)

    # Points for "letter_y" exercise (exercise no. 13)
    letter_y_right_side_points = [43, 57, 61, 76, 202, 212, 210, 214, 211, 170,
                                  140, 150, 169, 136, 172, 138]
    letter_y_left_side_points = [273, 291, 291, 306, 422, 432, 430, 434, 431, 395,
                                 369, 379, 394, 365, 397, 367]
    exercise_points['letter_y'] = \
        (letter_y_right_side_points, letter_y_left_side_points)

    right_side_points = list(set(eyebrows_raising_right_side_points +
                                 eyebrows_frowning_right_side_points +
                                 eyes_squeezing_right_side_points +
                                 forced_eyes_squeezing_right_side_points +
                                 nose_wrinkling_right_side_points +
                                 lips_struggling_right_side_points +
                                 letter_i_right_side_points +
                                 closed_smile_right_side_points +
                                 mouth_opening_right_side_points +
                                 cheeks_puffing_right_side_points +
                                 lower_lip_raising_right_side_points +
                                 letter_y_right_side_points
                                 ))

    left_side_points = list(set(eyebrows_raising_left_side_points +
                                eyebrows_frowning_left_side_points +
                                eyes_squeezing_left_side_points +
                                forced_eyes_squeezing_left_side_points +
                                nose_wrinkling_left_side_points +
                                lips_struggling_left_side_points +
                                letter_i_left_side_points +
                                closed_smile_left_side_points +
                                mouth_opening_left_side_points +
                                cheeks_puffing_left_side_points +
                                lower_lip_raising_left_side_points +
                                letter_y_left_side_points
                                ))

    exercise_points['rest_state'] = \
        (right_side_points, left_side_points)

    center_point = 195  # bridge of nose

    col_names = ['patient_name', 'time_point']
    for point in right_side_points:
        col_name = 'p' + f'{point:03}'
        col_names.append(col_name)

    symmetry_df = pd.DataFrame(columns=col_names)

    def __init__(self, patient_folder_path, patient_name):
        self.patient_folder_path = patient_folder_path
        self.patient_name = patient_name
        self.before_images_folder_path = ''
        self.after_images_folder_path = ''
