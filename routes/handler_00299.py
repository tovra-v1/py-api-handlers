from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xpathi-00/Handler00299', methods=['GET'])
	def Handler00299_get():
		return Handler00299_post()

	@app.route('/api/xpathi-00/Handler00299', methods=['POST'])
	def Handler00299_post():
		RESPONSE = ""

		import helpers.separate_request
		
		wrapped = helpers.separate_request.request_wrapper(request)
		param = wrapped.get_form_parameter("Handler00299")
		if not param:
			param = ""

		import configparser
		
		bar = 'safe!'
		conf81266 = configparser.ConfigParser()
		conf81266.add_section('section81266')
		conf81266.set('section81266', 'keyA-81266', 'a_Value')
		conf81266.set('section81266', 'keyB-81266', param)
		bar = conf81266.get('section81266', 'keyA-81266')

		import lxml.etree
		import helpers.utils

		try:
			fd = open(f'{helpers.utils.RES_DIR}/employees.xml', 'rb')
			root = lxml.etree.parse(fd)
			query = f'/Employees/Employee[@emplid=\'{bar.replace('\'', '&apos;')}\']'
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

