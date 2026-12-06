from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/pathtraver-00/Handler00355', methods=['GET'])
	def Handler00355_get():
		return Handler00355_post()

	@app.route('/api/pathtraver-00/Handler00355', methods=['POST'])
	def Handler00355_post():
		RESPONSE = ""

		param = ""
		for name in request.form.keys():
			if "Handler00355" in request.form.getlist(name):
				param = name
				break

		import configparser
		
		bar = 'safe!'
		conf4255 = configparser.ConfigParser()
		conf4255.add_section('section4255')
		conf4255.set('section4255', 'keyA-4255', 'a_Value')
		conf4255.set('section4255', 'keyB-4255', param)
		bar = conf4255.get('section4255', 'keyA-4255')

		import helpers.utils

		try:
			fileName = f'{helpers.utils.TESTFILES_DIR}/{bar}'
			fd = open(fileName, 'wb')
			RESPONSE += (
				f'Now ready to write to file: {escape_for_html(fileName)}'
			)
		except IOError as e:
			RESPONSE += (
				f'Problem reading from file \'{escape_for_html(fileName)}\': '
				f'{escape_for_html(e.strerror)}'
			)
		finally:
			try:
				if fd is not None:
					fd.close()
			except IOError:
				pass # "// we tried..."

		return RESPONSE

