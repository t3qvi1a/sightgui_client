import os
import utils

def process_result(filename, result):
    file_index = os.path.splitext(filename)[0].lower()
    image_path = "./patch_output/images/"
    results_path = "./patch_output/results/"
    trimmed_path = "./patch_output/trimmed/"

    try:
        result['labeled_image'].save(image_path + "labeled_image_" + file_index + ".png")
    except Exception as e:
        print(f"error: {e}")
    with open(results_path + "parsed_content_" + file_index + ".txt", "w", encoding = "utf-8") as f:
        f.write(result["parsed_content"])
    # with open(results_path + "label_coordinates.txt", "w", encoding = "utf-8") as f:
    #     f.write(str(result["label_coordinates"]))

    input_path = results_path + "parsed_content_" + file_index + ".txt"
    output_path = trimmed_path + "trimmed_" + file_index + ".txt"
    utils.simplify_icon_txt(input_path, output_path)

if __name__ == "__main__":
<<<<<<< HEAD
    # input_path = r"../../Datasets/uivision/images/"
    input_path = r"../../Datasets/screenshots/"
=======
    input_path = r"../../Datasets/uivision/images/"
    # input_path = r"../../Datasets/screenshots/"
>>>>>>> 15b5656a971f1a9b5cae4adfb648092a5b0da8c5
    valid_ext = {".jpg", ".png"}

    for root, dirs, files in os.walk(input_path):
        for filename in files:
            print(filename)
            if os.path.splitext(filename)[1].lower() in valid_ext:
                img_path = os.path.join(root, filename)
                print("Dealing with: " + img_path)

                result = utils.process_image(
                    image_path = img_path,
<<<<<<< HEAD
                    box_threshold = 0.8,
                    iou_threshold = 0.05,
=======
                    box_threshold = 0.98,
                    iou_threshold = 0.01,
>>>>>>> 15b5656a971f1a9b5cae4adfb648092a5b0da8c5
                    use_paddleocr = False,
                    imgsz = 640
                )

                if result['status'] == 'success':
                    process_result(filename, result)
