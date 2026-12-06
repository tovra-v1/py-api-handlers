from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/pathtraver-01/Handler01008', methods=['GET'])
	def Handler01008_get():
		return Handler01008_post()

	@app.route('/api/pathtraver-01/Handler01008', methods=['POST'])
	def Handler01008_post():
		RESPONSE = ""

		parts = request.path.split("/")
		param = parts[1]
		if not param:
			param = ""

		import configparser
		
		bar = 'safe!'
		conf92283 = configparser.ConfigParser()
		conf92283.add_section('section92283')
		conf92283.set('section92283', 'keyA-92283', 'a-Value')
		conf92283.set('section92283', 'keyB-92283', param)
		bar = conf92283.get('section92283', 'keyB-92283')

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

