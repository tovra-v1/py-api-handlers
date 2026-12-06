from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xpathi-02/Handler01125', methods=['GET'])
	def Handler01125_get():
		return Handler01125_post()

	@app.route('/api/xpathi-02/Handler01125', methods=['POST'])
	def Handler01125_post():
		RESPONSE = ""

		import helpers.separate_request
		scr = helpers.separate_request.request_wrapper(request)
		param = scr.get_safe_value("Handler01125")

		import configparser
		
		bar = 'safe!'
		conf98409 = configparser.ConfigParser()
		conf98409.add_section('section98409')
		conf98409.set('section98409', 'keyA-98409', 'a_Value')
		conf98409.set('section98409', 'keyB-98409', param)
		bar = conf98409.get('section98409', 'keyA-98409')

		import lxml.etree
		import helpers.utils

		try:
			fd = open(f'{helpers.utils.RES_DIR}/employees.xml', 'rb')
			root = lxml.etree.parse(fd)
			query = f'/Employees/Employee[@emplid=$name]'
			nodes = root.xpath(query, name=bar)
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

