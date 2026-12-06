from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xpathi-02/Handler01123', methods=['GET'])
	def Handler01123_get():
		return Handler01123_post()

	@app.route('/api/xpathi-02/Handler01123', methods=['POST'])
	def Handler01123_post():
		RESPONSE = ""

		import helpers.separate_request
		scr = helpers.separate_request.request_wrapper(request)
		param = scr.get_safe_value("Handler01123")

		import configparser
		
		bar = 'safe!'
		conf63527 = configparser.ConfigParser()
		conf63527.add_section('section63527')
		conf63527.set('section63527', 'keyA-63527', 'a_Value')
		conf63527.set('section63527', 'keyB-63527', param)
		bar = conf63527.get('section63527', 'keyA-63527')

		import lxml.etree
		import helpers.utils

		try:
			fd = open(f'{helpers.utils.RES_DIR}/employees.xml', 'rb')
			root = lxml.etree.parse(fd)
			query = "".join(['/Employees/Employee[@emplid=\'', bar, '\']'])

			nodes = root.xpath(query)
			node_strings = []
			for node in nodes:
				node_strings.append(' '.join([e.text for e in node]))

			RESPONSE += (
				f'Your XPATH query results are: <br>[ {', '.join(node_strings)} ]'
			)
		except:
			RESPONSE += (
				f'Error parsing XPath Query: \'{escape_for_html(query)}\''
			)

		return RESPONSE

