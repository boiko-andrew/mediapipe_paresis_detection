from pathlib import Path
from tkinter import *
from tkinter import filedialog as fd
from tkinter import ttk

import cv2
import mediapipe as mp
import pandas as pd

from folder_processor import FolderProcessor
from mediapipe_utils import get_exercise_symmetry
from patient_processor import PatientProcessor

patients_folder_path = ''
working_dir_path = '/'

BEFORE_TIME_POINT = 'before'
AFTER_TIME_POINT = 'after'

BEFORE_TIME_POINT_IMAGE_FOLDER = 'before_images'
AFTER_TIME_POINT_IMAGE_FOLDER = 'after_images'

IGNORED_POSTFIX = 'mediapipe_points'

EXCLUDE_LIST = ['patient_name', 'time_point']

f_processor = FolderProcessor(working_dir_path)


def select_folder():
    result = fd.askdirectory(
        title='Выберите папку для обработки',
        initialdir=working_dir_path)

    global patients_folder_path
    global f_processor
    if len(result) > 0:
        f_processor.folder_path = result
        folder_label.config(text=result)
        process_btn['state'] = NORMAL

    return 0


def process_folder():
    mp_face_mesh = mp.solutions.face_mesh
    face_mesh = mp_face_mesh.FaceMesh(min_detection_confidence=0.5, min_tracking_confidence=0.5,
                                      static_image_mode=True, refine_landmarks=True)

    rows = []

    global f_processor
    patient_names = f_processor.get_all_patient_names()
    process_label.config(text=f'Необходимо обработать {str(len(patient_names))} пациентов')

    for patient_name in patient_names:
        patient_folder_path = Path(f_processor.folder_path, patient_name)
        print(f'patient name is: {patient_name}')
        print(f'patient folder path is: {patient_folder_path}')
        p_processor = PatientProcessor(patient_folder_path, patient_name)

        patient_time_points = [item.name for item in
                               Path(p_processor.patient_folder_path).iterdir() if item.is_dir()]

        for patient_time_point in patient_time_points:

            if patient_time_point == BEFORE_TIME_POINT:
                patient_before_time_point_folder_path = Path(patient_folder_path, patient_time_point)
                print(f'patient time point is: {BEFORE_TIME_POINT}')
                print(f'patient time point folder path is: {patient_before_time_point_folder_path}')

                patient_before_time_point_folders = [item.name for item in
                                                     patient_before_time_point_folder_path.iterdir()
                                                     if item.is_dir()]

                for patient_before_time_point_folder in patient_before_time_point_folders:
                    if patient_before_time_point_folder == BEFORE_TIME_POINT_IMAGE_FOLDER:
                        patient_before_time_point_images_folder_path = \
                            Path(patient_before_time_point_folder_path, patient_before_time_point_folder)
                        print(f'patient before time point images folder path is: '
                              f'{patient_before_time_point_images_folder_path}')
                        p_processor.before_images_folder_path = str(patient_before_time_point_images_folder_path)

                        # Process patient's folder 'before_images'
                        if len(p_processor.before_images_folder_path) > 0:
                            before_images_file_names = [item.name for item
                                                        in Path(p_processor.before_images_folder_path).iterdir()
                                                        if not item.is_dir() and not IGNORED_POSTFIX in item.name]

                            for file_name in before_images_file_names:
                                # example: patient_name_after_frame_1728_cheeks_puffing.jpeg
                                exercise_name = file_name[file_name.find('frame') + 11: file_name.find('.jpeg')]
                                full_file_path = str(Path(p_processor.before_images_folder_path, file_name))
                                print(file_name)
                                print(exercise_name)
                                print(full_file_path)

                                image = cv2.imread(full_file_path)
                                image_width, image_height, _ = image.shape

                                results = face_mesh.process(cv2.cvtColor(image, cv2.COLOR_BGR2RGB))
                                image_landmarks = results.multi_face_landmarks[0].landmark

                                points = p_processor.exercise_points.get(exercise_name, 'Not Found')
                                if not points == 'Not Found':
                                    right_side_points = p_processor.exercise_points.get(exercise_name)[0]
                                    print('right side points:')
                                    print(right_side_points)

                                    left_side_points = p_processor.exercise_points.get(exercise_name)[1]
                                    print('left side points:')
                                    print(left_side_points)

                                    exercise_symmetry = \
                                        get_exercise_symmetry(image_landmarks, image_width, image_height,
                                                              [127, 195, 356], right_side_points, left_side_points)
                                    print(f'symmetry is: {exercise_symmetry:.2f}')

                                    print()

                                    rows.append({'patient_name': patient_name,
                                                 'time_point': patient_time_point,
                                                 'image_width': image_width,
                                                 'image_height': image_height,
                                                 'exercise_name': exercise_name,
                                                 'symmetry': exercise_symmetry})

                                else:
                                    continue

                            print()

                    else:
                        p_processor.before_images_folder_path = ''

            if patient_time_point == AFTER_TIME_POINT:
                patient_after_time_point_folder_path = Path(patient_folder_path, patient_time_point)
                print(f'patient time point is: {AFTER_TIME_POINT}')
                print(f'patient time point folder path is: {patient_after_time_point_folder_path}')

                patient_after_time_point_folders = [item.name for item in
                                                    patient_after_time_point_folder_path.iterdir()
                                                    if item.is_dir()]

                for patient_after_time_point_folder in patient_after_time_point_folders:
                    if patient_after_time_point_folder == AFTER_TIME_POINT_IMAGE_FOLDER:
                        patient_after_time_point_images_folder_path = \
                            Path(patient_after_time_point_folder_path, patient_after_time_point_folder)
                        print(f'patient after time point images folder path is: '
                              f'{patient_after_time_point_images_folder_path}')
                        p_processor.after_images_folder_path = str(patient_after_time_point_images_folder_path)

                        # Process patient's folder 'after_images'
                        if len(p_processor.after_images_folder_path) > 0:
                            after_images_file_names = [item.name for item
                                                       in Path(p_processor.after_images_folder_path).iterdir()
                                                       if not item.is_dir() and not IGNORED_POSTFIX in item.name]

                            for file_name in after_images_file_names:
                                exercise_name = file_name[file_name.find('frame') + 11: file_name.find('.jpeg')]
                                full_file_path = str(Path(p_processor.after_images_folder_path, file_name))
                                print(file_name)
                                print(exercise_name)
                                print(full_file_path)

                                image = cv2.imread(full_file_path)
                                image_width, image_height, _ = image.shape

                                results = face_mesh.process(cv2.cvtColor(image, cv2.COLOR_BGR2RGB))
                                image_landmarks = results.multi_face_landmarks[0].landmark

                                points = p_processor.exercise_points.get(exercise_name, 'Not Found')
                                if not points == 'Not Found':
                                    right_side_points = p_processor.exercise_points.get(exercise_name)[0]
                                    print('right side points:')
                                    print(right_side_points)

                                    left_side_points = p_processor.exercise_points.get(exercise_name)[1]
                                    print('left side points:')
                                    print(left_side_points)

                                    exercise_symmetry = \
                                        get_exercise_symmetry(image_landmarks, image_width, image_height,
                                                              [127, 195, 356], right_side_points, left_side_points)
                                    print(f'symmetry is: {exercise_symmetry:.2f}\n')

                                    rows.append({'patient_name': patient_name,
                                                 'time_point': patient_time_point,
                                                 'image_width': image_width,
                                                 'image_height': image_height,
                                                 'exercise_name': exercise_name,
                                                 'symmetry': exercise_symmetry})
                                else:
                                    continue

                            print()

                    else:
                        p_processor.after_images_folder_path = ''

    result_dataframe = pd.DataFrame(rows, columns=['patient_name', 'time_point', 'image_width', 'image_height',
                                                   'exercise_name', 'symmetry'])

    result_xlsx_full_file_path = str(Path(f_processor.folder_path, 'result.xlsx'))

    result_dataframe['image_width'] = result_dataframe['image_width'].astype('Int64')
    result_dataframe['image_height'] = result_dataframe['image_height'].astype('Int64')

    with pd.ExcelWriter(result_xlsx_full_file_path, engine='xlsxwriter') as writer:
        result_dataframe.to_excel(writer, index=False, sheet_name='Sheet1', startrow=1, header=False)

        workbook = writer.book
        worksheet = writer.sheets['Sheet1']

        header_format = workbook.add_format({
            'bold': False,
        })

        for col_num, value in enumerate(result_dataframe.columns.values):
            worksheet.write(0, col_num, value, header_format)

        fmt_int = workbook.add_format({'num_format': '0'})
        fmt_float = workbook.add_format({'num_format': '0.00'})

        column_formats = {
            'image_width': fmt_int,
            'image_height': fmt_int,
            'symmetry': fmt_float,
        }

        column_widths = {
            'patient_name': 20,
            'time_point': 10,
            'image_width': 12,
            'image_height': 12,
            'exercise_name': 20,
            'symmetry': 10,
        }

        for col_idx, col_name in enumerate(result_dataframe.columns):
            width = column_widths.get(col_name, 20)  # 20 — ширина по умолчанию
            fmt = column_formats.get(col_name, None)  # None — без спец. формата
            worksheet.set_column(col_idx, col_idx, width, fmt)


root = Tk()
root.title('Асимметрия')
root.geometry('770x230')

notebook = ttk.Notebook()
notebook.pack(expand=True, fill=BOTH)

frame1 = ttk.Frame(notebook)
frame2 = ttk.Frame(notebook)

frame1.pack(fill=BOTH, expand=True)
frame2.pack(fill=BOTH, expand=True)

notebook.add(frame1, text='Обработка файла')
notebook.add(frame2, text='Обработка папки')

folder_btn = ttk.Button(frame2, text='Папка с кадрами', command=select_folder)
folder_btn.place(x=20, y=20, width=140, height=30)

folder_label = ttk.Label(frame2, text='...')
folder_label.place(x=180, y=20, width=560, height=30)

process_btn = ttk.Button(frame2, text='Обработать', state=DISABLED,
                         command=process_folder)
process_btn.place(x=20, y=70, width=140, height=30)

process_label = ttk.Label(frame2, text='...')
process_label.place(x=180, y=70, width=560, height=30)

root.mainloop()
