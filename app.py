
import os
from flask import  Flask, request, redirect, url_for, render_template
from werkzeug.utils import secure_filename
import cv2
import numpe as np

app = Flask(__name__)


@app.route('/')
def load_form():
    return render_template('upload.html')


@app.route('/gray', methods=['POST'])
def upload_image():
    file = request.files['file']
    filename = secure_filename(file.filename)
    file_data = make_grayscale(file.read())
    with open(os.path.join('static/', filename),
    	      'wb') as f:
        f.write(file_data)

    display_message = 'Image successfully uploaded and displayed below'
    return render_template('upload.html', filename=filename, message = display_message)





def make_grascale(inpout_image):

	image_array = np.fromstring(input_image, dtype='unit8')
	print('Image Array:',image_array)

	
	decode_array_to_img = cv2.imdecode(image_array, cv2.IMREAD_UNCHANGED)
	print('Decode values of Image:', decode_array_to_img)
    

    converted_gray_img = cv2.cvtColor(decode_array_to_img, cv2.COLOR_RGB2GRAY)
    status, output_image = cv2.imencode('.PNG', converted_gray_img)
    print('Status:',status)

    return output_image


@app.route('/display/<filename>')
def display_image(filename):
    return redirect(url_for('static', filename=filename))



if __name__ == "__main__":
    app.run()


