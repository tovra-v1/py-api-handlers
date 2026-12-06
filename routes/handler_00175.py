from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/pathtraver-00/Handler00175', methods=['GET'])
	def Handler00175_get():
		return Handler00175_post()

	@app.route('/api/pathtraver-00/Handler00175', methods=['POST'])
	def Handler00175_post():
		RESPONSE = ""

		values = request.form.getlist("Handler00175")
		param = ""
		if values:
			param = values[0]

		import configparser
		
		bar = 'safe!'
		conf15913 = configparser.ConfigParser()
		conf15913.add_section('section15913')
		conf15913.set('section15913', 'keyA-15913', 'a-Value')
		conf15913.set('section15913', 'keyB-15913', param)
		bar = conf15913.get('section15913', 'keyB-15913')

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

