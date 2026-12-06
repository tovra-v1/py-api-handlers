from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xpathi-01/Handler00853', methods=['GET'])
	def Handler00853_get():
		return Handler00853_post()

	@app.route('/api/xpathi-01/Handler00853', methods=['POST'])
	def Handler00853_post():
		RESPONSE = ""

		import helpers.separate_request
		
		wrapped = helpers.separate_request.request_wrapper(request)
		param = wrapped.get_query_parameter("Handler00853")
		if not param:
			param = ""

		import configparser
		
		bar = 'safe!'
		conf31960 = configparser.ConfigParser()
		conf31960.add_section('section31960')
		conf31960.set('section31960', 'keyA-31960', 'a_Value')
		conf31960.set('section31960', 'keyB-31960', param)
		bar = conf31960.get('section31960', 'keyA-31960')

		import lxml.etree
		import helpers.utils

		try:
			fd = open(f'{helpers.utils.RES_DIR}/employees.xml', 'rb')
			root = lxml.etree.parse(fd)
			query = '/Employees/Employee[@emplid=\'' + bar + '\']'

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

